
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>TYPE CAREER | 나의 MBTI 직업 찾기</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Pretendard:wght@400;500;600;700;800;900&display=swap');

* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: Pretendard, sans-serif;
  color: white;
  background: #100d20;
  min-height: 100vh;
}
.bg {
  position: fixed;
  inset: 0;
  z-index: -1;
  background:
    radial-gradient(ellipse at 10% 10%, #6925a5 0%, transparent 40%),
    radial-gradient(ellipse at 90% 70%, #253a91 0%, transparent 40%),
    #100d20;
}
.container { max-width: 900px; margin: auto; padding: 35px 20px 70px; }
header { display: flex; justify-content: space-between; align-items: center; }
.logo { font-weight: 900; font-size: 22px; letter-spacing: 1px; }
.logo span { color: #c084fc; }
.tag { font-size: 11px; color: #d8b4fe; border: 1px solid #8653bb; padding: 8px 12px; border-radius: 30px; }
.hero { text-align: center; padding: 75px 0 35px; }
.eyebrow { color: #d8b4fe; letter-spacing: 3px; font-size: 12px; font-weight: 700; }
h1 { font-size: clamp(42px, 9vw, 76px); line-height: 1.08; margin: 20px 0; font-weight: 900; }
h1 span {
  background: linear-gradient(90deg,#e879f9,#818cf8,#67e8f9);
  -webkit-background-clip: text;
  color: transparent;
}
.subtitle { color: #b7b2ca; line-height: 1.8; }
.panel {
  background: rgba(255,255,255,.07);
  border: 1px solid rgba(255,255,255,.13);
  border-radius: 25px;
  padding: 28px;
  backdrop-filter: blur(18px);
  margin-top: 25px;
}
.panel h2 { font-size: 21px; margin: 0 0 8px; }
.hint { font-size: 13px; color: #aaa4bd; margin-bottom: 22px; }
.types { display: grid; grid-template-columns: repeat(4,1fr); gap: 10px; }
.type {
  padding: 17px 5px;
  background: rgba(255,255,255,.06);
  border: 1px solid rgba(255,255,255,.12);
  border-radius: 13px;
  color: white;
  font-weight: 800;
  font-size: 16px;
  cursor: pointer;
  transition: .2s;
}
.type:hover { transform: translateY(-3px); border-color: #d879fa; }
.type.active {
  background: linear-gradient(135deg,#9333ea,#6366f1);
  border-color: #d8b4fe;
  box-shadow: 0 5px 25px #9333ea55;
}
.main-btn {
  width: 100%;
  border: 0;
  border-radius: 14px;
  padding: 17px;
  margin-top: 22px;
  color: white;
  font-weight: 800;
  font-size: 16px;
  cursor: pointer;
  background: linear-gradient(90deg,#9333ea,#6366f1,#0ea5e9);
}
.main-btn:hover { filter: brightness(1.15); }
#result { display: none; margin-top: 28px; }
.result-top { text-align: center; padding: 20px 0; }
.big-type {
  font-size: 65px;
  font-weight: 900;
  background: linear-gradient(90deg,#e879f9,#818cf8);
  -webkit-background-clip: text;
  color: transparent;
}
.result-desc { color: #d0cadd; line-height: 1.8; }
.info-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.info-card {
  background: rgba(255,255,255,.06);
  border: 1px solid #ffffff18;
  padding: 20px;
  border-radius: 17px;
}
.info-card h3 { font-size: 14px; color: #d8b4fe; }
.info-card p { font-size: 14px; color: #ded9e9; line-height: 1.8; }
.careers { display: grid; gap: 12px; }
.career {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 17px;
  border-radius: 15px;
  background: rgba(255,255,255,.07);
  border: 1px solid #ffffff18;
}
.number { color: #d8b4fe; font-size: 20px; font-weight: 900; }
.career strong { font-size: 15px; }
.career small { display: block; color: #aaa4bd; margin-top: 5px; }
footer { text-align: center; color: #777187; font-size: 12px; margin-top: 50px; line-height: 1.8; }
@media(max-width:550px) {
  .types { grid-template-columns: repeat(4,1fr); gap: 7px; }
  .type { font-size: 13px; padding: 15px 2px; }
  .panel { padding: 20px; }
  .info-grid { grid-template-columns: 1fr; }
}
</style>
</head>
<body>
<div class="bg"></div>
<div class="container">
<header>
  <div class="logo">TYPE<span>.</span>CAREER</div>
  <div class="tag">PERSONALITY × CAREER</div>
</header>

<section class="hero">
  <div class="eyebrow">DISCOVER YOUR POTENTIAL</div>
  <h1>FIND YOUR<br><span>CAREER TYPE.</span></h1>
  <p class="subtitle">
    나의 MBTI로 발견하는 새로운 가능성.<br>
    나에게 어울리는 직업을 찾아보세요.
  </p>
</section>

<section class="panel">
  <h2>✨ 나의 MBTI는?</h2>
  <div class="hint">16가지 유형 중 나의 MBTI를 선택해주세요.</div>
  <div class="types" id="types"></div>
  <button class="main-btn" onclick="showResult()">나의 직업 유형 알아보기 →</button>
</section>

<section id="result" class="panel">
  <div class="result-top">
    <div class="eyebrow">YOUR PERSONALITY TYPE</div>
    <div class="big-type" id="rType"></div>
    <h2 id="rName"></h2>
    <p class="result-desc" id="rDesc"></p>
  </div>
  <div class="info-grid">
    <div class="info-card">
      <h3>💎 나의 강점</h3>
      <p id="rStrength"></p>
    </div>
    <div class="info-card">
      <h3>🌱 성장 포인트</h3>
      <p id="rCaution"></p>
    </div>
  </div>
  <h2 style="margin:30px 0 15px">🚀 추천 직업 TOP 5</h2>
  <div class="careers" id="rCareers"></div>
  <button class="main-btn" onclick="window.scrollTo({top:0,behavior:'smooth'})">
    다른 MBTI 알아보기 ↗
  </button>
</section>

<footer>
  TYPE.CAREER © 2026<br>
  MBTI는 자기 이해를 위한 참고 자료이며 직업 적합성을 확정하지 않습니다.
</footer>
</div>

<script>
const data = {
ISTJ:["현실적인 관리자","책임감이 강하고 체계적이며 사실과 원칙을 중요하게 생각합니다.","성실함, 꼼꼼함, 계획성","변화에 유연하게 대응하고 새로운 가능성도 고려해보세요.",["회계사","공무원","데이터 분석가","경영 관리자","품질 관리 전문가"]],
ISFJ:["따뜻한 수호자","타인을 세심하게 배려하고 맡은 일을 성실하게 수행하는 유형입니다.","배려심, 책임감, 관찰력","자신의 필요와 의견도 적극적으로 표현해보세요.",["간호사","교사","사회복지사","인사 담당자","상담사"]],
INFJ:["통찰력 있는 조언자","깊은 통찰력과 공감 능력을 바탕으로 의미 있는 일을 추구합니다.","공감 능력, 통찰력, 창의성","완벽한 결과보다 현실적인 실행을 우선해보세요.",["심리상담사","작가","UX 디자이너","교육 기획자","사회적 기업가"]],
INTJ:["전략적인 설계자","논리적인 사고와 장기적인 계획으로 목표를 달성하는 것을 좋아합니다.","전략적 사고, 독립성, 분석력","다른 사람의 감정과 의견에도 귀 기울여보세요.",["전략 기획자","연구원","소프트웨어 개발자","건축가","데이터 과학자"]],
ISTP:["논리적인 해결사","직접 경험하고 분석하면서 문제를 해결하는 실용적인 유형입니다.","분석력, 문제 해결력, 침착함","장기적인 목표와 협업에도 관심을 가져보세요.",["엔지니어","개발자","정비 전문가","제품 디자이너","보안 분석가"]],
ISFP:["감각적인 예술가","자유로운 표현과 감각적인 경험을 중요하게 생각합니다.","미적 감각, 공감, 유연성","자신의 생각을 적극적으로 표현하고 계획을 세워보세요.",["그래픽 디자이너","사진작가","일러스트레이터","플로리스트","콘텐츠 제작자"]],
INFP:["이상적인 중재자","자신만의 가치관과 상상력을 바탕으로 의미 있는 일을 추구합니다.","창의성, 공감, 상상력","아이디어를 구체적인 계획과 행동으로 연결해보세요.",["작가","콘텐츠 기획자","심리상담사","브랜드 기획자","UX 라이터"]],
INTP:["창의적인 사색가","호기심이 많고 복잡한 문제를 논리적으로 탐구하는 것을 좋아합니다.","논리력, 분석력, 독창성","아이디어를 실제 결과물로 완성하는 습관을 길러보세요.",["연구원","프로그래머","데이터 과학자","시스템 분석가","대학교수"]],
ESTP:["도전적인 실행가","활동적이고 현실 감각이 뛰어나며 빠른 판단을 선호합니다.","실행력, 순발력, 적응력","장기적인 계획과 세부적인 검토를 챙겨보세요.",["사업가","영업 전문가","마케팅 전문가","이벤트 기획자","스포츠 코치"]],
ESFP:["에너지 넘치는 엔터테이너","사람들과 어울리는 것을 좋아하고 즐거운 분위기를 만드는 데 능숙합니다.","친화력, 표현력, 긍정성","혼자 집중하는 시간과 장기적인 목표도 확보해보세요.",["방송인","배우","이벤트 플래너","서비스 기획자","홍보 전문가"]],
ENFP:["열정적인 아이디어 뱅크","새로운 가능성을 발견하고 사람들과 아이디어를 나누는 것을 좋아합니다.","창의성, 소통 능력, 열정","여러 관심사 중 우선순위를 정해 끝까지 실행해보세요.",["광고 기획자","마케터","작가","창업가","콘텐츠 크리에이터"]],
ENTP:["도전적인 발명가","새로운 아이디어와 다양한 관점을 탐구하며 변화를 즐깁니다.","창의적 사고, 논리력, 도전 정신","아이디어를 꾸준히 실행하고 마무리하는 습관을 길러보세요.",["창업가","전략 컨설턴트","제품 기획자","마케팅 전략가","변호사"]],
ESTJ:["효율적인 경영자","목표와 규칙을 중요하게 생각하며 조직을 체계적으로 이끄는 유형입니다.","리더십, 추진력, 조직력","다양한 관점과 유연한 접근 방식도 고려해보세요.",["프로젝트 매니저","경영 관리자","공무원","재무 관리자","운영 전문가"]],
ESFJ:["사교적인 협력가","사람들과 협력하고 주변을 세심하게 챙기는 것을 중요하게 생각합니다.","협동심, 친화력, 책임감","다른 사람의 기대와 자신의 목표 사이 균형을 찾아보세요.",["인사 담당자","교사","행사 기획자","고객 경험 전문가","사회복지사"]],
ENFJ:["따뜻한 리더","사람들의 성장을 돕고 공동의 목표를 이루는 데 관심이 많습니다.","리더십, 공감 능력, 소통 능력","자신의 에너지를 관리하고 혼자만의 시간도 가져보세요.",["교육자","HR 전문가","조직 컨설턴트","마케팅 매니저","상담 전문가"]],
ENTJ:["대담한 지휘관","목표 지향적이며 효율적인 전략을 세우고 실행하는 것을 좋아합니다.","리더십, 결단력, 전략적 사고","구성원의 감정과 과정의 중요성도 함께 고려해보세요.",["기업 경영자","경영 컨설턴트","프로젝트 디렉터","투자 분석가","사업 전략가"]]
};

let selected = "INFP";

const typeContainer = document.getElementById("types");
Object.keys(data).forEach(type => {
  const btn = document.createElement("button");
  btn.className = "type" + (type === selected ? " active" : "");
  btn.textContent = type;
  btn.onclick = () => {
    selected = type;
    document.querySelectorAll(".type").forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
  };
  typeContainer.appendChild(btn);
});

function showResult() {
  const d = data[selected];
  document.getElementById("rType").textContent = selected;
  document.getElementById("rName").textContent = d[0];
  document.getElementById("rDesc").textContent = d[1];
  document.getElementById("rStrength").textContent = d[2];
  document.getElementById("rCaution").textContent = d[3];

  const careers = document.getElementById("rCareers");
  careers.innerHTML = "";

  d[4].forEach((career, index) => {
    const item = document.createElement("div");
    item.className = "career";
    item.innerHTML = `
      <div class="number">0${index+1}</div>
      <div><strong>${career}</strong>
      <small>나의 성향과 연결해 탐색해 볼 만한 직업</small></div>
    `;
    careers.appendChild(item);
  });

  document.getElementById("result").style.display = "block";
  document.getElementById("result").scrollIntoView({behavior:"smooth"});
}
</script>
</body>
</html>
