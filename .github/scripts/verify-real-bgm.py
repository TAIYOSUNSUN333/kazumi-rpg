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
    page.evaluate("paused = true")
    for track in ('09', '10', '11'):
        for sample in ('cold', 'repeat'):
            if sample == 'cold':
                page.evaluate('''(id) => { audio.preparedRecordings.delete(id); }''', track)
            timing = page.evaluate("""async (id) => {
              const started=performance.now(), old=audio.playRecording;
              return await new Promise((resolve,reject) => {
                const timer=setTimeout(()=>{
                  audio.playRecording=old;
                  reject(Error('No recorded start '+JSON.stringify({id, current:audio.playingId,
                    recording:audio.recording, status:audio.recordingStatus.get(id), synth:audio.synthTrack})));
                },12000);
                audio.playRecording=function(recording, buffer, immediate) {
                  const result=old.call(this,recording,buffer,immediate);
                  if (recording === id && result) {
                    clearTimeout(timer);
                    audio.playRecording=old;
                    resolve({start_ms:+(performance.now()-started+this.musicFadeDelay*1000).toFixed(1),
                             loop:this.recordingSource.loop});
                  }
                  return result;
                };
                const enemy=id==='09'?{}:id==='10'?{boss:true,rank:'mid'}:{boss:true};
                setEncounterTrack(enemy,true);
              });
            }""",track)
            print(json.dumps({'id':track, 'sample':sample, **timing}))
            page.evaluate('setFieldTrack()')
            page.wait_for_function('audio.playingId === "13"')
    browser.close()
