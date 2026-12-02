import os

from playwright.sync_api import expect, sync_playwright

URL = os.getenv('KAZUMI_TEST_URL', 'http://127.0.0.1:39173/')


def named(page, text):
    return page.get_by_role('button', name=text, exact=True)


engine = os.getenv('KAZUMI_BROWSER', 'chromium')
with sync_playwright() as playwright:
    browser_type = getattr(playwright, engine)
    executable = os.getenv('KAZUMI_CHROMIUM') if engine == 'chromium' else None
    browser = browser_type.launch(executable_path=executable)
    context = browser.new_context(**playwright.devices['iPhone 13'])
    page = context.new_page()
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.goto(URL)
    expect(page.get_by_role('heading', name='一美のスター街道')).to_be_visible()
    expect(named(page, 'つづきから')).to_be_disabled()
    title_tab = context.new_page()
    title_tab.goto(URL)
    expect(named(title_tab, 'つづきから')).to_be_disabled()
    named(page, 'はじめる').tap()
    expect(page.locator('#panel-title')).to_contain_text('第一幕')
    expect(named(title_tab, 'つづきから')).to_be_enabled()
    title_tab.close()
    named(page, '読み方').tap()
    page.get_by_label('文章の表示速度').select_option('instant')
    named(page, '物語に戻る').tap()
    named(page, '次へ').tap()
    named(page, 'バックログ').tap()
    expect(page.locator('#panel-body')).to_contain_text('三度目の雪')
    named(page, '物語に戻る').tap()
    named(page, '保存してタイトルに戻る').tap()
    page.reload()
    named(page, 'つづきから').tap()
    expect(page.locator('#panel-body')).to_contain_text('村の子')
    page.wait_for_function('openingPrefs.speed === "instant"')

    taught = set()
    for _ in range(36):
        button = page.locator('#panel-buttons button').first
        label = button.inner_text()
        taught.add(label)
        button.tap()
        if label == '第1章へ':
            break
    assert {'浅い皿にご飯をよそう', '額から耳の後ろまで撫でる', '夕暮れの橋へ', '橋へ走る',
            '護り布を装備', '斬撃', '魔法', '防御', '薬草で回復', '必殺技', '第1章へ'} <= taught
    page.wait_for_function("mode === 'field' && readAdventure()?.version === 11 && !readOpening()")
    page.reload()
    expect(page.locator('#panel-buttons button')).to_have_count(2)
    # Field events can save before reload. Capture the slot before starting over.
    snapshot = page.evaluate("localStorage.getItem(slotKey(1))")
    assert snapshot is not None
    named(page, 'はじめる').tap()
    expect(page.locator('#panel-title')).to_contain_text('第一幕')
    assert page.evaluate("localStorage.getItem(slotKey(1))") == snapshot
    named(page, '保存してタイトルに戻る').tap()
    page.evaluate("storage.write('kazumi-slot',1)")
    page.reload()
    named(page, 'つづきから').tap()
    page.wait_for_function("mode === 'field'")
    page.evaluate('showRoadEpisode(roadEpisodes[1])')
    named(page,'食卓を囲む').tap()
    assert page.evaluate("readAdventure().story['aomori-bowl'] === 0")
    page.evaluate('activeEnemies(0)[7].hp=0; showRoadEpisode(roadEpisodes[7])')
    expect(page.locator('#panel-body')).to_contain_text('一人分の汁')
    page.evaluate('residentTalk(towns[0])')
    expect(page.get_by_role('img', name='ミナ')).to_be_visible()
    page.evaluate('recruitment(npcs.find(npc => npc.name === "一郎"))')
    expect(page.get_by_role('img', name='一郎の全身')).to_be_visible()
    named(page, 'はい').tap()
    expect(page.locator('#companion-arrival')).to_contain_text('一郎が旅に加わった')
    page.evaluate('done=true; showRoadFutures()')
    named(page,'自分の足で自由に旅立つ').tap()
    named(page,'この未来を選ぶ').tap()
    assert page.evaluate('readAdventure().story.ending === "free"')
    named(page,'旅を続ける').tap()
    page.wait_for_function("mode === 'field'")
    assert not errors, errors
    browser.close()
print('Six acts, practice actions, reading options, exact resume, save safety, resident portrait and recruitment verified')
