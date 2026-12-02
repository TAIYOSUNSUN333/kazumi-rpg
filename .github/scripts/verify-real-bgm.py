import json
import os
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page(viewport={'width':390,'height':844}, is_mobile=True,
                            has_touch=True, service_workers='block')
    page.goto(os.environ['KAZUMI_TEST_URL'])
    page.locator('#panel-title').tap()
    page.wait_for_function('audio.playingId === "01"')
    results = page.evaluate("""async () => {
      const rows = [];
      for (const track of bgmById.values()) {
        const buffer = await audio.decodeRecording(track.id, new AbortController().signal);
        if (!buffer) throw Error('Decode failed: ' + track.id);
        const channels = Array.from({length:buffer.numberOfChannels}, (_, i) => buffer.getChannelData(i));
        function quiet(from, step) {
          let index = from;
          while(index >= 0 && index < buffer.length &&
                channels.every(channel => Math.abs(channel[index]) < .001)) index += step;
          return Math.abs(index - from) / buffer.sampleRate * 1000;
        }
        rows.push({id:track.id, loop:track.loop, head_ms:+quiet(0,1).toFixed(1),
                   tail_ms:+quiet(buffer.length-1,-1).toFixed(1),
                   join_peak:+Math.max(...channels.map(c=>Math.abs(c[0]-c[c.length-1]))).toFixed(5)});
      }
      return rows;
    }""")
    assert len(results) == 30, results
    for row in results:
        print(json.dumps(row))
    page.get_by_role('button',name='はじめる',exact=True).tap()
    page.get_by_role('button',name='プロローグをスキップ',exact=True).tap()
    page.get_by_role('button',name='第1章へ',exact=True).tap()
    page.wait_for_function('audio.playingId === "13"')
    for track in ('09', '10', '11'):
        for sample in ('cold', 'repeat'):
            if sample == 'cold':
                page.evaluate('''(id) => { audio.preparedRecordings.delete(id); }''', track)
            timing = page.evaluate("""async (id) => {
              const ctx=audio.context, started=performance.now(), old=ctx.createBufferSource;
              return await new Promise((resolve,reject) => {
                const timer=setTimeout(()=>{ctx.createBufferSource=old;reject(Error('No recorded start '+id));},8000);
                ctx.createBufferSource=function() {
                  const src=old.call(this), start=src.start;
                  src.start=function(when,...args) {
                    if (audio.playingId === id && src.buffer && src.loop) {
                      const expectedMs = Math.max(0,(when-ctx.currentTime)*1000);
                      clearTimeout(timer);
                      ctx.createBufferSource=old;
                      resolve({start_ms:+(performance.now()-started+expectedMs).toFixed(1),loop:src.loop});
                    }
                    return start.call(this,when,...args);
                  };
                  return src;
                };
                const enemy=id==='09'?{}:id==='10'?{boss:true,rank:'mid'}:{boss:true};
                setEncounterTrack(enemy,true);
              });
            }""",track)
            print(json.dumps({'id':track, 'sample':sample, **timing}))
            page.evaluate('setFieldTrack()')
            page.wait_for_function('audio.playingId === "13"')
    browser.close()
