import os

from playwright.sync_api import sync_playwright


URL = os.getenv('KAZUMI_TEST_URL', 'http://127.0.0.1:39173/')
ENGINE = os.getenv('KAZUMI_BROWSER', 'chromium')


with sync_playwright() as pw:
    browser = getattr(pw, ENGINE).launch(
        executable_path=os.getenv('KAZUMI_CHROMIUM') if ENGINE == 'chromium' else None)
    context = browser.new_context(**pw.devices['iPhone 13'], service_workers='block')
    page = context.new_page()
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    attempts = []

    def retry_title(route):
        attempts.append(route.request.url)
        if len(attempts) == 1:
            route.fulfill(status=503)
        else:
            route.continue_()

    context.route('**/bgm_01.mp3?*', retry_title)
    page.goto(URL, wait_until='load')
    assert page.evaluate('!audio.context')
    page.touchscreen.tap(15, 45)
    page.wait_for_function('audio.playingId === "01" && audio.context.state === "running"')
    assert len(attempts) >= 2
    for label in ['はじめる', 'プロローグをスキップ', '第1章へ']:
        page.get_by_role('button', name=label, exact=True).tap()
    page.wait_for_function('outdoorView() && audio.playingId === "13" && audio.recordingSource.loop')
    page.evaluate("""async () => {
      await audio.context.suspend();
      window.dispatchEvent(new PageTransitionEvent('pageshow'));
    }""")
    page.wait_for_function('audio.context.state === "running" && audio.playingId === "13"')

    # The centers of entrances and the paths from the street must be traversable.
    assert page.evaluate("""() => towns.every(town => {
      const sites = town.sites.filter(site => site.kind !== 'secret');
      return sites.every(site => {
        const approach = site.row + (site.upper ? 14 : -14);
        return fieldStepClear(site.x,approach,site.x,site.row) &&
          sites.every(other => site === other || Math.hypot(site.x-other.x,site.row-other.row) >= 84);
      });
    })""")

    page.evaluate("""() => {
      fieldSafeUntil = clock+60;
      player.x = 140;
      player.y = 103;
      player.gold = 271;
      save();
    }""")
    page.wait_for_function('fieldConversation?.name === towns[0].resident')
    page.evaluate('player.x = 30')
    page.wait_for_function('fieldConversation?.opacity <= 0')
    page.evaluate('player.x = 180')
    page.wait_for_function('Math.abs(player.x-fieldCamera-320) < 16 && sceneView.scale >= 2.8')
    snapshot = page.evaluate('JSON.stringify(readAdventure())')
    page.evaluate("""() => {
      window.testRotations = 0;
      matchMedia('(orientation: portrait)').addEventListener('change', () => window.testRotations++);
    }""")
    for rotation, viewport in enumerate([{'width': 844, 'height': 390}, {'width': 390, 'height': 844}], 1):
        page.set_viewport_size(viewport)
        page.wait_for_function("""({rotation, width}) =>
          testRotations >= rotation && canvas.clientWidth === width &&
          sceneView.height === Math.round(640 * canvas.clientHeight / width)""",
                               arg={'rotation': rotation, 'width': viewport['width']})
        assert page.evaluate("""() => {
          const bounds = canvas.getBoundingClientRect();
          const point = canvasPoint(bounds.width/2,bounds.height/2);
          return Math.abs(point.x-320) < 1 && Math.abs(player.x-fieldCamera-point.x) < 16 &&
            Math.abs((fieldY(player.x,player.y)-fieldCameraY)-point.y) < 30;
        }""")
        assert page.evaluate('JSON.stringify(readAdventure())') == snapshot
    page.mouse.move(45, 300)
    page.mouse.down()
    page.mouse.move(95, 300)
    page.wait_for_function('player.x > 186')
    page.mouse.up()
    page.wait_for_function('joystick.id === null')

    # A v11 coordinate that now falls inside a building must load onto a clear lane.
    page.evaluate("""() => {
      const legacy = readAdventure();
      legacy.x = 67;
      legacy.y = 41;
      storage.write(saveKey,legacy);
    }""")
    page.reload(wait_until='load')
    page.get_by_role('button', name='つづきから', exact=True).tap()
    page.wait_for_function('outdoorView() && player.gold === 271 && player.x === 67 && !fieldBarrier(player.x,player.y)')
    assert page.evaluate('readAdventure().version === 11')
    assert not errors, errors
    browser.close()
    print(f'{ENGINE} iPhone 13: entrances, NPC fade, camera, rotation, v11 save, MP3 retry and resume OK')
