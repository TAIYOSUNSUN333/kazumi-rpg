import os
from playwright.sync_api import expect, sync_playwright

URL = os.getenv('KAZUMI_TEST_URL', 'http://127.0.0.1:39173/')
engine = os.getenv('KAZUMI_BROWSER', 'chromium')

with sync_playwright() as playwright:
    launch = getattr(playwright, engine).launch
    browser = launch(executable_path=os.getenv('KAZUMI_CHROMIUM') if engine == 'chromium' else None)
    for device, motion in [('iPhone 13','no-preference'), ('Pixel 7','reduce')]:
        page = browser.new_page(**playwright.devices[device], reduced_motion=motion)
        errors = []
        page.on('pageerror',lambda error:errors.append(str(error)))
        press = lambda text: page.get_by_role('button',name=text,exact=True).tap()
        page.goto(URL)
        for text in ['はじめから','プロローグをスキップ','第1章へ']:
            press(text)
        expect(page.locator('#actions')).to_be_visible()
        # The first sword can clear a full-health field enemy with its third hit.
        assert page.evaluate("""() => {
          const enemy = activeEnemies(0)[0];
          for (let i=0;i<2;i++) hurtFieldEnemy(enemy,attackPower(),true);
          if (!enemy.hp) return false;
          hurtFieldEnemy(enemy,attackPower(),true);
          return !enemy.hp;
        }""")
        page.evaluate('fieldSafeUntil=clock+90; encounter(activeEnemies(0)[2])')
        expect(page.locator('#boss-warning')).to_be_hidden()
        page.evaluate('escapeBattle(); encounter(activeEnemies(0)[6])')
        warning = page.locator('#boss-warning')
        expect(warning).to_be_visible()
        expect(page.locator('#boss-warning-label')).to_have_text('【！】WARNING')
        assert page.evaluate("battle.age===0 && !movementAllowed() && audio.recording!=='10'")
        if motion == 'reduce':
            assert warning.evaluate("element=>getComputedStyle(element,'::before').animationName") == 'none'
        expect(warning).to_have_attribute('data-stage','reveal',timeout=6000)
        expect(page.locator('#boss-warning-art')).to_be_visible()
        expect(page.locator('#boss-warning-label')).to_have_text('桜鎌の番人')
        expect(warning).to_be_hidden(timeout=3000)
        assert page.evaluate("audio.recording==='10'")
        page.evaluate('player.mp=maxMP()')
        page.wait_for_function('movementAllowed()')
        # Use the normal battle control rather than calling the special directly.
        press('必殺技')
        expect(page.locator('#skill-cut-in-name')).to_have_text('星閃の一撃')
        expect(page.locator('#skill-cut-in-art .skill-face')).to_be_visible()
        page.evaluate('escapeBattle();openMenu()')
        press('設定')
        page.get_by_label('ボス警告の点滅').uncheck()
        page.get_by_label('ボス登場時の画面振動').uncheck()
        page.evaluate('resume(); encounter(activeEnemies(0)[6])')
        expect(warning).to_have_attribute('data-flash','false')
        expect(warning).to_have_attribute('data-shake','false')
        page.evaluate('escapeBattle()')
        expect(warning).to_be_hidden()
        assert not errors, errors
        page.close()
    browser.close()
print('Portrait/landscape device controls, field sword, boss warning, motion toggles and portrait cut-in verified')
