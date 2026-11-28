// Optional chapter conversations use stable IDs, independently of the world map and battle saves.
const roadEpisodes = [
  {id:'aomori-bell',title:'鈴を包む布',person:'渡し守',where:()=>true,lines:[
    '渡し守「荷車は川を越えたよ。渡し賃を払う手が震えていた。あんな急ぎ方じゃ、向こうで水も飲めていないだろう」',
    '一美は鈴を強く握り直した。許す気にはなれなかった。相手にも喉があると教えられるだけで、追いかける道がすこし違って見えた。'
  ],choices:[
    ['鈴を見せる','渡し守「その傷は以前、うちの台所でも見た。お母さんが直そうとしていたんだ」'],
    ['鈴を手の中にしまう','渡し守「言わなくていい。荷車の轍は、流れの浅いほうで途切れた」']
  ]},
  {id:'aomori-bowl',title:'冷めない汁',person:'ミナ',where:()=>true,lines:[
    'ミナはせんべい汁を煮ていた。最後の一切れをどちらの椀に入れるか迷い、結局割って両方に浮かべた。',
    'ミナ「あなたのお母さん、こうすると汁をふやした気分になれるって言ったよ。一美はどう思う？」'
  ],choices:[
    ['食卓を囲む','湯気の向こうで、ミナは一美が食べ終わるまで次の質問をしなかった。'],
    ['汁を持って橋へ行く','ミナは蓋をきつく結んだ。「冷めたら誰かに分けてあげて」']
  ]},
  {id:'aomori-scar',title:'古い刃の傷',person:'鍛冶見習い',where:()=>player.x>=155||checkpoint>0,lines:[
    '鍛冶見習い「この傷は刃物を打ち合わせた跡だ。新しい刃に替えたほうが、次は楽に斬れるよ」',
    '手放せない理由を、自分でもうまく言えなかった。試しに別の柄を握ると、指の置き場所を一つずつ考えなければならなかった。'
  ],choices:[
    ['古い柄の巻き直しを頼む','刃の傷はそのままに、布の端だけが結び直された。'],
    ['手入れの仕方を教わる','砥石に水を差し、見習いは「傷があっても、角度は選べる」と言った。']
  ]},
  {id:'aomori-lamp',title:'ねぷたの顔',person:'村の職人',where:()=>player.x>=260||checkpoint>0,lines:[
    'ねぷたの紙には勇ましい目が描かれている。裏へ回ると、下描きを何度も直した跡が墨のにじみとして残っていた。',
    '村の職人「子どもが本気で泣いたから、口の角度だけ変えた。怖い顔も、見る相手で仕事が変わる」',
    '一美は荷車の御者の面を思い出した。面の下の顔を、ひとつも知らない。'
  ]},
  {id:'aomori-window',title:'待つ側の灯り',person:'宿の女将',where:()=>player.x>=400||checkpoint>0,lines:[
    '窓辺に灯が一つ余っている。女将は宿帳を閉じ、「帰るはずだった家族が遅れると、消せない癖がついた」と言った。',
    '一美「つけておいても、帰ってこないこともある」',
    '宿の女将「そうだよ。それでも今夜は、帰ってくるかもしれない人に貸しておく」'
  ],choices:[
    ['灯りのそばで休む','一美は鈴を机に置いた。帰る場所には、待つ人がいてもいいと思えた。'],
    ['灯りはそのままに出発する','宿を出ても、あの窓の色だけは道の先まで覚えていた。']
  ]},
  {id:'aomori-letter',title:'まだ書けない手紙',person:'アカネ',where:()=>player.x>=590||checkpoint>0,lines:[
    'アカネは手紙を裏返した。「帰れない、と書いてから、どうしてなのか考えていた。たぶん、それを言いたくないんだ」',
    '一美は宛名を書かなかった。ソソが文字を読めないせいではない。まだ届けようとしなければ、書いた言葉は約束にならない気がした。'
  ],choices:[
    ['帰ったら話す、と書く','アカネは紙を折り直し、開けやすいように角を残した。'],
    ['白い紙を預かる','「あとから書けるって、ずいぶん贅沢だよね」と、アカネは笑った。']
  ]},
  {id:'aomori-tracks',title:'轍の終わり',person:'渡し守',where:()=>!activeEnemies(0)[6].hp,lines:[
    '中ボスが退いた先の土には、重い荷車が川岸で一度だけ切り返した跡があった。水面に映る轍は、その先へ伸びている。',
    '渡し守「川は同じ向きに流れている。逆に見えるなら、川底で何かが変わり始めたんだろう」',
    '一美は布で鈴を包み直した。ソソの跡を追うことと、世界の異変を調べることが、初めて同じ道になった。'
  ]},
  {id:'aomori-table',title:'残しておく椀',person:'ミナ',where:()=>!activeEnemies(0)[7].hp,lines:[
    '峠を越える前にミナへ会うと、鈴を知っている人の名を一つ教えてくれた。秋田の杉の里では、帰らない人のための椀も木から削るという。',
    'ミナ「約束は、帰る日を決めることだけじゃないよ。また会ったとき、どんな顔で迎えるか考えておくことも、約束だと思う」'
  ],choices:[
    ['旅の話を持ち帰ると約束する','ミナは椀を戸棚の一番手前へ戻した。'],
    ['会えるときに、また会おうと言う','ミナは少し考えて「そのくらいの約束のほうが長く続くかもね」と言った。']
  ]}
];

let roadStory = {};
function roadStorySnapshot() {
  return {...roadStory};
}
function restoreRoadStory(data) {
  roadStory = {};
  if (roadFutures.some(future=>future.id === data?.ending)) roadStory.ending = data.ending;
  for (const entry of roadEpisodes) {
    const mark = data?.[entry.id];
    if (Number.isInteger(mark) && mark >= 0 && mark < (entry.choices?.length ?? 1)) roadStory[entry.id] = mark;
  }
}

function showRoadStory() {
  const available = roadEpisodes.filter(entry=>entry.where() || Object.hasOwn(roadStory,entry.id));
  panel('旅の物語　青森',[],[
    ...available.map(entry=>[entry.title + (Object.hasOwn(roadStory,entry.id) ? '　既読' : ''),()=>showRoadEpisode(entry)]),
    ['メニューに戻る',openMenu]
  ]);
}

function showRoadEpisode(entry) {
  const back = () => {
    setFieldTrack();
    showRoadStory();
  };
  const choices = entry.choices || [['心に留める','']];
  const person = {name:entry.person,key:entry.person+'・0'};
  const select = index => {
    roadStory[entry.id] = index;
    save();
    const result = choices[index][1];
    if (result) panel(entry.title,[result],[['旅の物語に戻る',back]],person);
    else back();
  };
  if (entry.id === 'aomori-bowl') audio.setTrack('home','02');
  else if (entry.id === 'aomori-window' || entry.id === 'aomori-table') audio.setTrack('home','21');
  const lines = [...entry.lines];
  if (entry.id === 'aomori-table' && Object.hasOwn(roadStory,'aomori-bowl')) {
    lines.unshift(roadStory['aomori-bowl'] === 0 ?
      'ミナ「この前一緒に食べたから、一人分の汁の作り方を忘れてしまった」' :
      'ミナ「橋へ持っていったあの椀が戻ったよ。誰かが洗ってくれたみたい」');
  }
  if (Object.hasOwn(roadStory,entry.id)) {
    panel(entry.title,[...lines,choices[roadStory[entry.id]][1]],[['旅の物語に戻る',back]],person);
  } else {
    panel(entry.title,lines,[...choices.map(([label],index)=>[label,()=>select(index)]),['後で読む',back]],person);
  }
}

const roadFutures = [
  {id:'family',name:'家族と暮らす',available:()=>Boolean(family.spouse || family.children.length),lines:()=>[
    '日暮れに椀を並べると、椀の数は旅に出る前より多くなった。',
    family.children.length ? family.children[0].name+'が汁をこぼした。何も言わずに布を差し出そうとすると、小さな手が先に布を取った。' :
      (family.spouse || '家族')+'は一美より先に火鉢の炭を足した。ふたりが別々に覚えてきた冬の過ごし方が、同じ家に根を下ろしていく。'
  ]},
  {id:'love',name:'愛する人と旅を続ける',available:()=>Boolean(roadPartner()),lines:()=>[
    (roadPartner() || 'かつて一緒に歩いた人')+'と歩く道では、どちらが先に起きるかすら毎日は決まらない。',
    '一美が物音を聞いてふり返ると、相手はもう風のほうを見ていた。「明日も、どちらかが道を決めよう。どちらが決めるかは、明日でいい」'
  ]},
  {id:'soso',name:'ソソと静かに暮らす',available:()=>joined,lines:()=>[
    '一美は窓辺の釘に鈴を掛けた。晴れた朝だけ風が吹き込み、ときどきソソが耳を持ち上げる。',
    '二人分の餌を買うほど遠くへは出かけない日もある。長かった旅でいちばん欲しかったのは、こういう戸を何度でも開けることだった。'
  ]},
  {id:'friends',name:'仲間と新しい道を築く',available:()=>activeCompanions().length>0,lines:()=>[
    '集めた地図を広げ、書き込んだのは英雄の名前ではなく、その日に休める家だった。',
    '誰でも道を使えるように、誰にも道を歩くように強いないように。それだけ決めて、仲間たちは地図の余白を残した。'
  ]},
  {id:'free',name:'自分の足で自由に旅立つ',available:()=>true,lines:()=>[
    '荷を一つにまとめると、まだ行っていない場所に持っていける重さになった。',
    '一人の区間では、歩幅を合わせる必要がない。けれど誰かの足音に出会ったとき、立ち止まることも一美にはできる。ソソは好きな場所を歩き、好きなときに戻ってくる。'
  ]},
  {id:'managed',name:'文明の灯を受け取る',available:()=>true,lines:()=>[
    'レグルスの記録を使い、飢えを告げる灯りだけを町々へ戻した。一美は最初の夜、消しておける場所に灯のスイッチを付けた。',
    '灯りがあるから寒い夜を越えられる。消せるから、どんな朝に起きるかを誰かに決められずに済む。'
  ]},
  {id:'together',name:'あなたのいる、不完全な世界',available:()=>roadEpisodes.every(entry=>Object.hasOwn(roadStory,entry.id)),lines:()=>[
    '秋田から預かった木椀に青森のせんべい汁を注いだ。椀の縁は少し歪み、机の上では安定しない。',
    '一美が両手を添えると、向かいからソソの鈴が鳴った。机の傷も椀の傾きも、二人で暮らしてきた日付のように見えた。',
    '完璧な世界より、あなたのいる、不完全な世界を。'
  ]}
];

function roadPartner() {
  return family.spouse || Object.keys(family.relationships).find(name=>family.relationships[name].stage === 'dating');
}

function showRoadFutures() {
  if (!done) return;
  const chosen = roadFutures.find(future=>future.id === roadStory.ending);
  const choices = chosen ? [[chosen.name,()=>showRoadFuture(chosen)]] :
    roadFutures.filter(future=>future.available()).map(future=>[future.name,()=>confirmRoadFuture(future)]);
  panel('その先の暮らし',['旅はここで終わらない。これからの日々を選べる。'],[...choices,['探索に戻る',enterField]]);
}

function confirmRoadFuture(future) {
  panel(future.name,['この暮らしを旅の結末に記録します。'],
    [['この未来を選ぶ',()=> {
      roadStory.ending = future.id;
      save();
      showRoadFuture(future);
    }],['選び直す',showRoadFutures]]);
}

function showRoadFuture(future) {
  panel(future.name,future.lines(),[['旅を続ける',enterField]],{name:'一美'});
}
