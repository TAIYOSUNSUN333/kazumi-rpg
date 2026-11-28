const bossWarningRanks = {
  mid:{label:'中ボス',warning:3.1,reveal:.85},
  major:{label:'大ボス',warning:3.35,reveal:.95},
  trial:{label:'四天王',warning:3.65,reveal:1.0},
  final:{label:'ラスボス',warning:3.85,reveal:1.1}
};

function bossWarningPreferences() {
  const prefs = storage.read('kazumi-boss-warning');
  return {flash:prefs?.flash !== false,shake:prefs?.shake !== false};
}

function bossWarningSettings() {
  const prefs = bossWarningPreferences();
  for (const [key,text] of [['flash','ボス警告の点滅'],['shake','ボス登場時の画面振動']]) {
    const label = document.createElement('label');
    const checkbox = document.createElement('input');
    checkbox.type = 'checkbox';
    checkbox.checked = prefs[key];
    checkbox.onchange = () => {
      prefs[key] = checkbox.checked;
      storage.write('kazumi-boss-warning',prefs);
    };
    label.append(checkbox,text);
    $('panel-body').append(label);
  }
}

function beginBossWarning(enemy) {
  if (!enemy.boss) return false;
  const rank = isFinalBoss(enemy) ? 'final' : enemy.trial !== undefined ? 'trial' :
    enemy.rank === 'mid' ? 'mid' : 'major';
  const style = bossWarningRanks[rank];
  const view = $('boss-warning');
  const prefs = bossWarningPreferences();
  battle.intro = {enemy,rank,style,age:0,revealed:false};
  view.dataset.rank = rank;
  view.dataset.flash = String(prefs.flash);
  view.dataset.shake = String(prefs.shake);
  view.dataset.stage = 'warning';
  view.hidden = false;
  $('boss-warning-label').textContent = '【！】WARNING';
  $('boss-warning-detail').textContent = '';
  $('boss-warning-art').hidden = true;
  audio.bossWarning(Object.keys(bossWarningRanks).indexOf(rank));
  audio.primeRecording(encounterMusic(enemy)[1]);
  return true;
}

function revealBoss(intro) {
  const {enemy,style,rank} = intro;
  intro.revealed = true;
  $('boss-warning').dataset.stage = 'reveal';
  $('boss-warning-label').textContent = enemy.name;
  const memory = rank === 'final' && roadStory['aomori-bell'] === 0 ? '　鈴を見せたあの日を思い出した。' :
    rank === 'final' && family.children.length ? '　食卓に並ぶ小さな椀を思い出した。' : '';
  $('boss-warning-detail').textContent = style.label+memory;
  const card = $('boss-warning-art');
  const asset = rank === 'trial' ? 'emperor-'+enemy.trial :
    rank === 'final' ? 'boss-'+(enemy.chapter === last ? 2 : 1) :
    enemy.chapter === 9 && rank === 'major' ? 'boss-0' : null;
  const art = asset && picture(asset) || creatureArt(enemy);
  const display = card.getContext('2d');
  display.clearRect(0,0,card.width,card.height);
  const scale = Math.min(card.width/art.width,card.height/art.height);
  const width = art.width*scale, height = art.height*scale;
  display.drawImage(art,(card.width-width)/2,(card.height-height)/2,width,height);
  card.hidden = false;
  audio.play('quake');
}

function advanceBossWarning(dt) {
  const intro = battle?.intro;
  if (!intro) return false;
  intro.age += dt;
  if (!intro.revealed && intro.age >= intro.style.warning) revealBoss(intro);
  if (intro.age >= intro.style.warning+intro.style.reveal) {
    $('boss-warning').hidden = true;
    battle.intro = null;
    setEncounterTrack(intro.enemy,true);
  }
  return true;
}
