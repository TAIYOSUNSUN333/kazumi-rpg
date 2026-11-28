// The opening checkpoints live alongside the existing adventure slot.
const openingActs = ['雪明かりの家','雨粒の向こう','ふたり分の食卓','ほどけた鈴','星を渡る声','最初の一歩'];
const openingScenes = [
  {act:0,bg:0,face:0,mood:'sad',text:'雪の朝は、戸を開ける前からわかる。山から下りてくる風の音が、村じゅうを埋めてしまうからだ。八つの一美は火鉢に最後の炭を置き、まだ温まらない手で二人分の椀を出した。母がいなくなって、もう三度目の雪だった。大きい椀だけを棚へ戻すのに、その朝もずいぶん時間がかかった。'},
  {act:0,bg:0,face:0,mood:'sad',text:'春になれば、村の子は坂を駆け下りて川で遊んだ。一美はその足音を聞きながら、家々の戸口に薪を置いて回った。ありがとう、と言われるたび、どういたしまして、と答えた。ほんとうは、また明日、と言ってほしかった。けれど約束は、相手にも言ってもらわなくては約束にならない。'},
  {act:0,bg:2,face:1,mood:'calm',text:'古い剣を壁の釘から外せるほど背が伸びても、家はすこしも広くならなかった。仕事を終えると、一美は剣の柄に巻いた布を縫い直す。縫い目の数だけ、言わなかったことが増えた。村祭りの帰り道で見上げた夜には、星が息をするほど近く見えた。それでも道は、いつも一人分だった。'},
  {act:0,bg:2,face:1,mood:'alert',text:'薪を割るため、戸口に藁束を立てた。母が教えたのは、どこを斬るかより、いつ指の力を抜くかだった。片手で柄を握り、狙ったところまで刃が届くのを待つ。藁がほどけ、埃の中で夕日が一本ずつ光った。',action:'古い剣で藁束を斬る',effect:'attack'},
  {act:1,bg:1,face:1,mood:'alert',text:'夏の終わり、坂に流れる雨水が履物を洗っていった。垣根の下で、何かが小さく鳴いた。風かと思い通り過ぎると、もう一度。今度の声は雨に負けるほど細かった。一美は荷を石垣へ置き、泥にひざをついて、垣根の隙間に傘をかざした。'},
  {act:1,bg:1,face:2,mood:'sad',text:'水のたまった割れ鉢の陰に、子猫がいた。黒い耳はぺたりと寝て、白い鼻先だけが暗がりに浮いている。一美が差し出した手のひらを見て、子猫は勇ましく牙をむいた。その直後、くしゃみをした。声を立てて笑ったのは、いつ以来だろう。子猫も、くしゃみをしたことが不服そうだった。',action:'傘を傾けて雨をよける'},
  {act:1,bg:2,face:2,mood:'calm',text:'家に帰り、着物の裾を裂いて子猫を包んだ。汁のしみたご飯を浅い皿に分ける。子猫はにおいを嗅いで、戸口と一美を見比べ、それからおそるおそる一口食べた。背中を撫でるのは、食べ終わってからでいい。急いで仲良くなる必要はなかった。明日も会えるのだから。',action:'浅い皿にご飯をよそう'},
  {act:1,bg:2,face:1,mood:'warm',text:'一美「雨が屋根を打つと、そ、そ、って聞こえるね。あなたはソソ」\n返事の代わりに、子猫は一美の袖のほつれを噛んだ。その晩、ふるさとの名をたずねる人も、ここにいていいと許す人もいなかった。ふたりとも何も言わず、同じ火が消えるのを待っていた。'},
  {act:2,bg:2,face:3,mood:'warm',text:'秋、ソソは棚の上から煮干しを盗み、見つかると自分の皿へ半分だけ戻した。一美が深刻な顔で帳面をつけると、筆の穂先を抱えて寝た。暮らしは前よりも不便になった。魚が足りない。糸がからまる。眠ろうとすれば足先が重い。それなのに、戸を開けるのが毎日待ち遠しかった。'},
  {act:2,bg:2,face:3,mood:'warm',text:'冬には火鉢のそばがソソの定位置だった。ある夜、消えかけた炭へ息を吹きかける一美のひざに、ソソが前足を置いた。触れてもいいよ、と言われた気がした。一美は指を一本だけ、鼻先の高さに止める。ソソは自分から額を寄せ、ひげを左右に広げた。',action:'額から耳の後ろまで撫でる'},
  {act:2,bg:3,face:3,mood:'calm',text:'桜の咲くころ、夕方になると川まで散歩した。帰りには西の空がゆっくり藍に変わる。木から落ちる花びらをソソがひとつ追うたび、一美は立ち止まった。何をそんなに急いでいたのか、以前の自分なら問いもしなかった。たまに遠回りをすると、焼きたての餅のにおいがした。',action:'川沿いの道をいっしょに歩く', trail:['川辺へ','桜の木へ','夕暮れの橋へ']},
  {act:2,bg:3,face:1,mood:'warm',text:'一美「ねえ、また明日も来よう」\nソソは川を見たまま、短く鳴いた。返事だと思うことにした。いい風の夜だった。首輪の鈴が一度鳴り、それから足音がぴたりと合った。約束とは何かと聞かれたら、一美はもう難しい顔をしなかっただろう。そのときはそれで足りた。'},
  {act:3,bg:2,face:1,mood:'alert',text:'別れは、なんでもない朝に来た。椀に湯を注いでいると、表で荷車が止まった。馬の鼻息、砂利を擦る車輪、聞いたことのない長い沈黙。それから鈴が鳴った。いちどきに三回。湯が手の甲にこぼれたことに気づいたのは、戸口へ駆け出したあとだった。',action:'戸を押し開ける'},
  {act:3,bg:4,face:4,mood:'alert',text:'霧の中の荷車に、白い前足が見えた。御者は振り返った。雲の模様の外套、月のように色のない面。声をかける前に手綱が跳ね、家と荷車のあいだへ霧が流れ込んだ。車輪は橋へ向かう。坂を滑り落ちるように走れば、まだ間に合う。',action:'荷車を追って走る', trail:['濡れた坂を下る','足跡をたどる','橋へ走る']},
  {act:3,bg:4,face:1,mood:'sad',text:'橋にたどり着くと板は濡れ、縄が揺れていた。対岸には杉林しかない。くぼみに、見慣れた鈴が落ちていた。拾おうとして指がうまく曲がらず、一美はずっと鈴の横に手を置いていた。大声で呼んだつもりだったが、自分の耳にも息の音しか届かなかった。',action:'鈴を拾う'},
  {act:3,bg:4,face:1,mood:'sad',text:'どうしてあのとき、もっと早く戸を開けなかったのだろう。どうして、もう少し丈夫な首輪を買わなかったのだろう。問いは次々に立ち上がり、追いかける先を隠してしまう。一美は鈴を二度振った。つづくはずの小さな音がない。その不在だけが、正確に行くべき方角を指していた。'},
  {act:4,bg:5,face:5,mood:'calm',text:'杉林の石段を、光が一段ずつ下りてきた。女神の衣の裾に、川で見た夕方の色が溜まっていた。\n女神「この鈴には、まだ帰り道が残っています。耳をすませなさい。怖くても、終わったことにしない声が聞こえるはず」'},
  {act:4,bg:5,face:1,mood:'alert',text:'一美「私には、これしかありません」\n柄の布は擦り切れ、刀身は曇っている。女神は剣を受け取らなかった。\n女神「握っているのはあなた。手放したのも、あなたではありません」\nその言葉で、ようやく流れた涙が、土へ落ちる前に光った。'},
  {act:4,bg:5,face:5,mood:'warm',text:'光は鉄を新しくしたのではなかった。暗がりに目が慣れるように、一美は古い剣の重さを改めて知った。刃を変えなくても、何を守るかで握り方は変わる。女神は立ち上がり、石段の下を指した。何かが道を塞いでいる。逃げるなら、今だった。',action:'鈴を握って石段を下りる'},
  {act:5,bg:4,face:1,mood:'alert',text:'道の中央に、荷車からこぼれた影が腹ばいになっていた。近づくと、ごく短く低い警告音を出す。女神にも一美にも向けられたものではない。追い詰められたまま、目に入るものを何でも脅している。仕留めるために振るう剣ではない。通り抜けるために踏み出す足を、一美は決めた。'},
  {act:5,bg:4,face:1,mood:'alert',duel:true,text:'女神「最初の一撃を急がないで。踏み込み、守り、相手が立て直す前に動くのです」'},
  {act:5,bg:5,face:1,mood:'warm',text:'影がほどけると、坂道に光が射した。勝った、と言うより、まだ進める、という気がした。一美は剣を拭いて鞘へ戻し、拾った鈴を手首の紐に結んだ。焼き餅を買った帰り道とは違う。けれど家へ戻る道も、ソソのいる場所へ行く道も、ここから同じ空の下を続いている。'},
  {act:5,bg:3,face:1,mood:'warm',logo:true,text:'待っていて、ソソ。今度は私が、あなたを守るから。'}
];

const openingTracks = ['02','03','03','04','05','05'];
const openingPractice = [
  ['護り布を装備','風が腕をすり抜ける。女神から渡された護り布を巻けば、剣を握る手が安定する。','seal'],
  ['斬撃','影が跳ねた。先に布を巻いた腕で受け、相手が着地する足もとを狙う。','attack'],
  ['防御','影が身を沈めた。いまは斬り返すときではない。剣を立て、足を止めて突進を受ける。','hit'],
  ['魔法','影が遠ざかった。剣では届かない。指先に残る光を、開いた隙へ放つ。','magic'],
  ['薬草で回復','力が入ったとき、腕を浅く斬られていたことに気づく。次の攻撃までに傷をふさぐ。','holy'],
  ['必殺技','影の刃が折れ、足もとの霧に星が映る。鈴が一度鳴った。ふたりで帰る道を、ここから開く。','special']
];
let openingState = null;
let openingTimer = 0;
let openingAuto = false;
let openingPrefs;
const openingKey = () => saveKey+'-prologue';

function readOpening(key = saveKey) {
  const item = storage.read(key+'-prologue');
  if (!item || item.version !== 1 || !Number.isInteger(item.scene) ||
      item.scene < 0 || item.scene >= openingScenes.length) return null;
  return {version:1,scene:item.scene,step:numeric(item.step,0,0,openingPractice.length)};
}

function openingVisual(modeName, scene) {
  const art = $('opening-art');
  $('game').dataset.opening = modeName;
  art.hidden = !modeName;
  art.dataset.background = scene?.bg ?? 5;
  art.dataset.mood = scene?.mood || 'calm';
  art.dataset.scene = scene ? openingState.scene : 'title';
  const cast = $('opening-cast');
  cast.hidden = !scene || scene.logo || scene.duel;
  cast.dataset.face = scene?.face ?? 1;
  if (scene?.face === 1 && scene.mood !== 'calm') cast.dataset.expression = scene.mood;
  else delete cast.dataset.expression;
}

function useOpeningLogo() {
  const title = $('panel-title');
  title.classList.add('opening-logo');
  title.replaceChildren();
  for (const [text,cls] of [['一美の','logo-name'],['スター街道','logo-main']]) {
    const part = document.createElement('span');
    part.className = cls;
    part.textContent = text;
    title.append(part);
  }
  title.setAttribute('aria-label','一美のスター街道');
}

function clearOpeningTimer() {
  clearTimeout(openingTimer);
  openingTimer = 0;
}

function startOpening(data = null) {
  openingState = data || {version:1,scene:0,step:0};
  openingAuto = false;
  openingPrefs = storage.read('kazumi-prologue-prefs') || {speed:'normal'};
  mode = 'title';
  renderOpening();
  audio.primeRecording('09');
}

function renderOpening() {
  clearOpeningTimer();
  const scene = openingScenes[openingState.scene];
  const step = openingState.step;
  const practice = scene.duel && openingPractice[step];
  openingVisual('story',scene);
  const track = scene.duel ? '09' : openingTracks[scene.act];
  audio.setTrack('home',track);
  const label = scene.trail ? scene.trail[Math.min(step,scene.trail.length-1)] : scene.logo ? '第1章へ' : practice ? practice[0] : scene.duel ? '影を越える' :
    scene.action || '次へ';
  const text = scene.text + (practice ? '\n'+practice[1] : scene.duel ? '\n影は朝の光へほどけていった。' : '');
  const chapterTitle = '第' + '一二三四五六'[scene.act] + '幕　' + openingActs[scene.act];
  panel(chapterTitle,text.split('\n'),[[label,advanceOpening],['バックログ',showOpeningLog],
    ['読み方',showOpeningSettings],['保存してタイトルに戻る',() => {
      if (storage.write(openingKey(),openingState)) showTitle();
      else say('このブラウザでは保存できません。',4);
    }],['プロローグをスキップ',confirmOpeningSkip]]);
  $('panel').dataset.kind = 'opening-story';
  $('panel').scrollTop = 0;
  if (scene.logo) useOpeningLogo();
  $('opening-art').dataset.duel = String(Boolean(scene.duel));
  if (scene.duel) renderPractice(step);
  if (scene.trail) renderOpeningTrail(scene.trail,step);
  const delay = {fast:7,normal:30,slow:62,instant:0}[openingPrefs.speed] ?? 30;
  for (const line of $('panel-body').querySelectorAll('p')) {
    line.classList.add('opening-line');
    line.style.setProperty('--reveal-duration',(line.textContent.length*delay)+'ms');
  }
  if (openingAuto && !scene.action && !scene.duel && !scene.logo) {
    const pace = {slow:420,normal:260,fast:130,instant:150}[openingPrefs.speed] ?? 260;
    openingTimer = setTimeout(advanceOpening,Math.max(3500,Array.from(text).length*pace+2200));
  }
  storage.write(openingKey(),openingState);
}

function renderOpeningTrail(stops,step) {
  const track = document.createElement('ol');
  track.className = 'opening-trail';
  for (const [index,stop] of stops.entries()) {
    const point = document.createElement('li');
    point.textContent = stop;
    if (index === step) point.setAttribute('aria-current','step');
    track.append(point);
  }
  $('panel-body').append(track);
}

function renderPractice(step) {
  const status = document.createElement('p');
  status.className = 'opening-practice';
  status.setAttribute('role','status');
  const health = [72,72,72,48,48,91,91][step];
  const enemy = [100,100,73,73,38,38,0][step];
  for (const [label,hp] of [['一美',health],['道を塞ぐ影',enemy]]) {
    const meter = document.createElement('progress');
    meter.max = 100;
    meter.value = hp;
    meter.setAttribute('aria-label',label+'のHP');
    const caption = document.createElement('span');
    caption.textContent = label+' '+hp+' HP';
    status.append(caption,meter);
  }
  $('panel-body').prepend(status);
  $('opening-art').dataset.practice = step;
}

function advanceOpening() {
  if (!openingState) return;
  const scene = openingScenes[openingState.scene];
  if (scene.logo) return finishOpening();
  if (scene.trail && openingState.step < scene.trail.length-1) {
    openingState.step++;
    audio.play(scene.act === 3 ? 'jump' : 'step');
    renderOpening();
    return;
  }
  if (scene.duel && openingState.step < openingPractice.length) {
    const [, , effect] = openingPractice[openingState.step++];
    audio.play(effect);
    if (effect === 'special') showSkillCutIn('一美','星閃の一撃');
    if (!artMotion.matches) $('opening-art').animate([{filter:'brightness(1.35)'},{filter:'brightness(1)'}],
      {duration:250});
    renderOpening();
    return;
  }
  if (scene.duel) audio.play('victory');
  else if (scene.action) audio.play(scene.effect || (scene.act === 3 ? 'encounter' : 'holy'));
  openingState.scene++;
  openingState.step = 0;
  renderOpening();
}

function showOpeningLog() {
  clearOpeningTimer();
  openingAuto = false;
  const transcript = openingScenes.slice(0,openingState.scene+1).flatMap((scene,index) => {
    const header = index === 0 || openingScenes[index-1].act !== scene.act ? [openingActs[scene.act]] : [];
    return [...header,...scene.text.split('\n')];
  });
  panel('バックログ',transcript,[['物語に戻る',renderOpening]]);
  $('panel').dataset.kind = 'opening-story';
  $('panel').scrollTop = $('panel').scrollHeight;
}

function showOpeningSettings() {
  clearOpeningTimer();
  panel('読み方',[],[
    [openingAuto ? 'オートを止める' : 'オートで読み進める',() => { openingAuto = !openingAuto; renderOpening(); }],
    ['物語に戻る',renderOpening]
  ]);
  $('panel').dataset.kind = 'opening-story';
  const label = document.createElement('label');
  label.textContent = '文章の表示速度 ';
  const select = document.createElement('select');
  for (const [value,text] of [['slow','ゆっくり'],['normal','ふつう'],['fast','速い'],['instant','一括']]) {
    select.add(new Option(text,value));
  }
  select.value = openingPrefs.speed;
  select.onchange = () => {
    openingPrefs.speed = select.value;
    storage.write('kazumi-prologue-prefs',openingPrefs);
  };
  label.append(select);
  $('panel-body').append(label);
}

function confirmOpeningSkip() {
  clearOpeningTimer();
  panel('第1章から始めますか？',['プロローグを飛ばして、街道での冒険を始めます。'],[
    ['第1章へ',finishOpening],['物語に戻る',renderOpening]
  ]);
  $('panel').dataset.kind = 'opening-story';
}

function finishOpening() {
  clearOpeningTimer();
  if (readAdventure()) return showTitle();
  openingState = null;
  openingVisual('');
  family = newFamily(townDay());
  enterField();
  say('行きたい方向へ画面を押して指をずらす。右下の剣で斬る。',7);
  if (save()) {
    try { localStorage.removeItem(openingKey()); } catch {}
  }
}
