<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AI x BIO: 새로운 생명 과학의 패러다임과 투자 인사이트</title>
<script src="https://cdn.tailwindcss.com"></script>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<style>
body {
    background-color: #0F172A;
    color: #F8FAFC;
    font-family: 'Pretendard', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
}
.chart-container {
    position: relative;
    width: 100%;
    max-width: 800px;
    margin-left: auto;
    margin-right: auto;
    height: 300px;
    max-height: 400px;
}
@media (min-width: 768px) {
    .chart-container {
        height: 380px;
    }
}
.gradient-text {
    background: linear-gradient(to right, #06B6D4, #8B5CF6, #EC4899);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.glass-card {
    background: rgba(30, 41, 59, 0.7);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 1rem;
}
.accent-border {
    border-left: 4px solid #06B6D4;
}
@keyframes pulse-soft {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.7; }
}
.loading-pulse {
    animation: pulse-soft 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
}
</style>
</head>
<body class="antialiased selection:bg-cyan-500 selection:text-white">

<nav class="sticky top-0 z-50 glass-card rounded-none border-t-0 border-l-0 border-r-0 border-b border-gray-700 p-4 shadow-lg">
    <div class="max-w-7xl mx-auto flex justify-between items-center">
        <h1 class="text-xl font-bold tracking-tight"><span class="text-cyan-400">AI</span> x <span class="text-fuchsia-400">BIO</span></h1>
        <div class="hidden md:flex space-x-6 text-sm font-medium text-gray-300">
            <a href="#why" class="hover:text-cyan-400 transition">융합의 배경</a>
            <a href="#how" class="hover:text-cyan-400 transition">현재의 적용</a>
            <a href="#future" class="hover:text-cyan-400 transition">미래 전망</a>
            <a href="#market" class="hover:text-cyan-400 transition">주가 & 투자 인사이트</a>
            <a href="#ai-analyzer" class="text-cyan-400 font-bold">✨ 분석기</a>
        </div>
    </div>
</nav>

<header class="py-20 px-6 text-center max-w-5xl mx-auto">
    <h2 class="text-5xl md:text-7xl font-extrabold mb-6 tracking-tight gradient-text">생명 과학의 특이점 도래</h2>
    <p class="text-xl md:text-2xl text-gray-400 mb-10 leading-relaxed">
        인공지능과 바이오테크놀로지의 결합은 단순한 기술 진보를 넘어, 인류의 질병 정복과 수명 연장을 향한 거대한 사회적 움직임입니다. 데이터와 연산 능력이 생명의 코드를 해독하고 재구성하는 새로운 시대의 서막을 분석합니다.
    </p>
    <div class="inline-flex items-center justify-center space-x-2 bg-slate-800 rounded-full px-6 py-3 border border-slate-700 shadow-[0_0_15px_rgba(6,182,212,0.5)]">
        <span class="text-cyan-400 text-2xl font-bold">50% +</span>
        <span class="text-gray-300 font-medium">AI 도입을 통한 신약 개발 소요 시간 단축 기대치</span>
    </div>
</header>

<main class="max-w-7xl mx-auto px-6 pb-24 space-y-24">

    <section id="ai-analyzer" class="scroll-mt-24">
        <div class="mb-10 text-center">
            <h3 class="text-3xl font-bold text-white mb-4">✨ AI-바이오 실시간 전략 분석기</h3>
            <p class="text-lg text-gray-400 max-w-2xl mx-auto">관심 있는 질병, 신약 타겟, 또는 바이오 기업명을 입력하세요. Gemini AI가 해당 분야의 융합 전략과 미래 가치를 분석합니다.</p>
        </div>

        <div class="glass-card p-8 max-w-4xl mx-auto border-2 border-cyan-500/30">
            <div class="flex flex-col space-y-4">
                <input type="text" id="aiQuery" placeholder="예: 알츠하이머 신약 개발 AI 전략, 엔비디아의 바이오 사업 전망 등" class="w-full bg-slate-900 border border-slate-700 rounded-lg py-4 px-6 text-white focus:outline-none focus:border-cyan-500 transition shadow-inner" onkeypress="if(event.key==='Enter') analyzeAiBio()">
                <button id="analyzeBtn" onclick="analyzeAiBio()" class="w-full bg-gradient-to-r from-cyan-500 to-fuchsia-500 hover:from-cyan-400 hover:to-fuchsia-400 text-white font-bold py-4 rounded-lg transition-all transform hover:scale-[1.01] active:scale-[0.99] shadow-lg flex items-center justify-center space-x-2">
                    <span>✨ 인공지능 분석 및 통찰 생성</span>
                </button>
            </div>

            <div id="loadingBox" class="hidden mt-8 text-center space-y-4">
                <div class="inline-block w-12 h-12 border-4 border-cyan-500 border-t-transparent rounded-full animate-spin"></div>
                <p class="text-cyan-400 font-medium loading-pulse">방대한 바이오 데이터와 AI 알고리즘을 분석하는 중입니다...</p>
            </div>

            <div id="resultBox" class="hidden mt-8 p-6 bg-slate-900/50 rounded-xl border border-slate-700 leading-relaxed text-gray-300">
                <div id="analysisContent" class="space-y-4"></div>
            </div>

            <div id="errorBox" class="hidden mt-8 p-4 bg-red-900/20 border border-red-500/50 rounded-xl text-red-400 text-center"></div>
        </div>
    </section>

    <section id="why" class="scroll-mt-24">
        <div class="mb-10">
            <h3 class="text-3xl font-bold text-white mb-4 flex items-center"><span class="text-cyan-400 mr-3">01.</span> 왜 지금인가? (Drivers of Convergence)</h3>
            <p class="text-lg text-gray-400 leading-relaxed accent-border pl-4">
                과거의 바이오 산업은 막대한 자본과 시간이 소요되는 '시행착오(Trial and Error)'에 의존했습니다. 그러나 넥스트 제너레이션 시퀀싱(NGS)의 발전으로 유전체 데이터가 폭발적으로 축적되었고, 이를 처리할 수 있는 GPU 중심의 강력한 연산 능력과 딥러닝 알고리즘이 성숙하면서 두 산업의 결합은 필연적인 결과가 되었습니다.
            </p>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
            <div class="glass-card p-6 shadow-xl">
                <h4 class="text-xl font-semibold mb-2 text-fuchsia-400">데이터 비용의 기하급수적 하락</h4>
                <p class="text-sm text-gray-400 mb-6">인간 게놈 시퀀싱 비용의 급감은 바이오 데이터의 빅데이터화를 이끌었으며, 이는 AI 모델을 학습시킬 핵심 원료가 되었습니다.</p>
                <div class="chart-container">
                    <canvas id="genomeCostChart"></canvas>
                </div>
            </div>
            <div class="glass-card p-6 shadow-xl flex flex-col justify-center">
                <h4 class="text-xl font-semibold mb-4 text-cyan-400">융합을 가속하는 3대 동인</h4>
                <ul class="space-y-6">
                    <li class="flex items-start">
                        <span class="text-2xl mr-4">💾</span>
                        <div>
                            <strong class="text-white block text-lg">초거대 데이터(Big Data)의 축적</strong>
                            <span class="text-gray-400 text-sm">전 세계 의료/유전체 데이터의 연평균 36% 증가. AI가 학습할 수 있는 환경 완성.</span>
                        </div>
                    </li>
                    <li class="flex items-start">
                        <span class="text-2xl mr-4">⚡</span>
                        <div>
                            <strong class="text-white block text-lg">컴퓨팅 파워(Computing Power)의 도약</strong>
                            <span class="text-gray-400 text-sm">엔비디아 등 GPU 기술의 진화로 수십억 개의 화합물 조합을 단시간에 연산 가능.</span>
                        </div>
                    </li>
                    <li class="flex items-start">
                        <span class="text-2xl mr-4">🧠</span>
                        <div>
                            <strong class="text-white block text-lg">알고리즘(Algorithm)의 진화</strong>
                            <span class="text-gray-400 text-sm">트랜스포머 모델 및 그래프 신경망(GNN)을 활용한 단백질 구조 예측 및 화합물 생성 기술 확보.</span>
                        </div>
                    </li>
                </ul>
            </div>
        </div>
    </section>

    <section id="how" class="scroll-mt-24">
        <div class="mb-10">
            <h3 class="text-3xl font-bold text-white mb-4 flex items-center"><span class="text-purple-400 mr-3">02.</span> 현재 어떻게 적용되고 있는가?</h3>
            <p class="text-lg text-gray-400 leading-relaxed accent-border pl-4">
                현재 AI는 제약 산업의 가장 큰 난제인 '신약 후보물질 탐색' 단계를 혁신하고 있습니다. 구글 딥마인드의 알파폴드(AlphaFold)가 단백질 3D 구조를 규명한 이후, 표적 항암제 개발, 희귀질환 치료제 디자인, 맞춤형 유전체 분석 등에서 실질적인 파이프라인 단축 결과를 도출해내고 있습니다.
            </p>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
            <div class="glass-card p-6 shadow-xl">
                <h4 class="text-xl font-semibold mb-2 text-white">전통적 방식 vs AI 활용 방식 비교</h4>
                <p class="text-sm text-gray-400 mb-6">AI는 초기 탐색 및 전임상 단계에서 압도적인 비용 및 시간 절감 효과를 보여줍니다. 이는 바이오텍의 현금 흐름을 극적으로 개선합니다.</p>
                <div class="chart-container">
                    <canvas id="costTimeChart"></canvas>
                </div>
            </div>
            <div class="glass-card p-6 shadow-xl">
                <h4 class="text-xl font-semibold mb-2 text-white">AI-바이오 기술 적용 분야 분포</h4>
                <p class="text-sm text-gray-400 mb-6">가장 많은 자본이 신약 후보물질 발굴에 투입되고 있으며, 점차 진단 및 맞춤형 의료로 확장 중입니다.</p>
                <div class="chart-container">
                    <canvas id="applicationAreaChart"></canvas>
                </div>
            </div>
        </div>

        <div class="glass-card p-8 shadow-xl">
            <h4 class="text-xl font-semibold mb-6 text-center text-cyan-400">AI 기반 신약 개발 프로세스 (In-Silico Process)</h4>
            <div class="flex flex-col md:flex-row items-center justify-between space-y-4 md:space-y-0 text-center">
                <div class="bg-slate-800 p-4 rounded-lg border border-cyan-500/30 w-full md:w-1/4">
                    <div class="text-3xl mb-2">🧬</div>
                    <div class="font-bold text-white mb-1">타겟 질환/단백질 식별</div>
                    <div class="text-xs text-gray-400">문헌 및 유전체 데이터 AI 분석</div>
                </div>
                <div class="text-cyan-400 text-2xl rotate-90 md:rotate-0">➔</div>
                <div class="bg-slate-800 p-4 rounded-lg border border-purple-500/30 w-full md:w-1/4">
                    <div class="text-3xl mb-2">🧪</div>
                    <div class="font-bold text-white mb-1">후보물질 가상 탐색</div>
                    <div class="text-xs text-gray-400">수십억 개 화합물 결합력 시뮬레이션</div>
                </div>
                <div class="text-purple-400 text-2xl rotate-90 md:rotate-0">➔</div>
                <div class="bg-slate-800 p-4 rounded-lg border border-fuchsia-500/30 w-full md:w-1/4">
                    <div class="text-3xl mb-2">⚙️</div>
                    <div class="font-bold text-white mb-1">물질 최적화 (ADMET)</div>
                    <div class="text-xs text-gray-400">독성, 흡수율 등 체내 반응 AI 예측</div>
                </div>
                <div class="text-fuchsia-400 text-2xl rotate-90 md:rotate-0">➔</div>
                <div class="bg-slate-800 p-4 rounded-lg border border-green-500/30 w-full md:w-1/4">
                    <div class="text-3xl mb-2">🔬</div>
                    <div class="font-bold text-white mb-1">전임상 및 임상 진입</div>
                    <div class="text-xs text-gray-400">최적화된 소수의 물질만 실험실 검증</div>
                </div>
            </div>
        </div>
    </section>

    <section id="future" class="scroll-mt-24">
        <div class="mb-10">
            <h3 class="text-3xl font-bold text-white mb-4 flex items-center"><span class="text-fuchsia-400 mr-3">03.</span> 앞으로 어떻게 적용될 것인가?</h3>
            <p class="text-lg text-gray-400 leading-relaxed accent-border pl-4">
                미래의 AI-바이오 융합은 단순 보조 도구를 넘어, '디지털 트윈'을 통한 가상 임상시험, 환자 개인의 DNA에 맞춘 실시간 맞춤형 항암 수액 설계, 그리고 완전히 새로운 단백질 구조를 창조해내는 '합성 생물학(Synthetic Biology)'의 영역으로 확장될 것입니다.
            </p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div class="glass-card p-6 border-t-4 border-t-cyan-400 hover:bg-slate-800 transition duration-300">
                <h4 class="text-lg font-bold text-white mb-3">가상 임상시험 (In-Silico Trials)</h4>
                <p class="text-sm text-gray-400">환자의 유전자 데이터를 기반으로 생성된 '디지털 트윈'에 신약을 투여하여 부작용과 효능을 사전에 예측합니다. 동물 실험의 윤리적 문제를 해결하고 임상 실패율을 극적으로 낮춥니다.</p>
            </div>
            <div class="glass-card p-6 border-t-4 border-t-purple-400 hover:bg-slate-800 transition duration-300">
                <h4 class="text-lg font-bold text-white mb-3">생성형 AI 합성 생물학</h4>
                <p class="text-sm text-gray-400">자연계에 존재하지 않는 아미노산 서열을 AI가 스스로 설계하여, 플라스틱을 분해하는 미생물이나 특정 암세포만 타격하는 스마트 나노 단백질을 창조해냅니다.</p>
            </div>
            <div class="glass-card p-6 border-t-4 border-t-fuchsia-400 hover:bg-slate-800 transition duration-300">
                <h4 class="text-lg font-bold text-white mb-3">초개인화 RNA 치료제</h4>
                <p class="text-sm text-gray-400">환자의 생체 데이터가 병원에 입력되면, AI가 실시간으로 환자의 돌연변이에 정확히 결합하는 mRNA 염기서열을 디자인하고 단시일 내에 맞춤형 백신/치료제를 프린팅합니다.</p>
            </div>
        </div>
    </section>

    <section id="market" class="scroll-mt-24">
        <div class="mb-10">
            <h3 class="text-3xl font-bold text-white mb-4 flex items-center"><span class="text-green-400 mr-3">04.</span> 산업 주가 전망 및 날카로운 투자 통찰</h3>
            <p class="text-lg text-gray-400 leading-relaxed accent-border pl-4">
                주식 시장에서 바이오텍의 가치 평가 기준이 바뀌고 있습니다. 과거에는 '파이프라인의 개수와 임상 단계'가 핵심이었다면, 이제는 <strong>'양질의 고유 데이터 확보량'</strong>과 <strong>'AI 알고리즘의 고도화 수준'</strong>이 밸류에이션 프리미엄을 결정짓습니다. AI 융합은 바이오 시장을 '승자독식(Winner Takes All)' 구조로 재편할 것입니다.
            </p>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
            <div class="glass-card p-6 shadow-xl">
                <h4 class="text-xl font-semibold mb-2 text-white">AI-Bio 융합 섹터 vs 전통 제약주 수익률 시뮬레이션</h4>
                <p class="text-sm text-gray-400 mb-6">AI 기반 신약 개발사 및 의료 AI 솔루션 기업들의 인덱스는 기술 성숙도에 따라 전통 제약/바이오 ETF 대비 막대한 알파(Alpha)를 창출할 것으로 예상됩니다.</p>
                <div class="chart-container">
                    <canvas id="stockIndexChart"></canvas>
                </div>
            </div>
            <div class="glass-card p-6 shadow-xl flex flex-col justify-center bg-gradient-to-br from-slate-800 to-slate-900 border border-cyan-500/20">
                <h4 class="text-2xl font-bold mb-6 text-transparent bg-clip-text bg-gradient-to-r from-cyan-400 to-green-400">투자 인사이트 (Investment Thesis)</h4>
                
                <div class="space-y-4">
                    <div class="p-4 bg-black/30 rounded-lg border border-gray-700">
                        <h5 class="font-bold text-cyan-300 mb-1">1. 데이터 독점 기업이 새로운 빅파마</h5>
                        <p class="text-sm text-gray-400">알고리즘은 점차 오픈소스로 풀리고 상향 평준화될 것입니다. 결국 승패는 누가 독보적인 병원 임상 데이터나 희귀 환자 코호트 데이터를 독점하고 있느냐에 달렸습니다. 양질의 데이터를 파트너링할 수 있는 플랫폼 기업의 주가가 리레이팅될 것입니다.</p>
                    </div>
                    <div class="p-4 bg-black/30 rounded-lg border border-gray-700">
                        <h5 class="font-bold text-purple-300 mb-1">2. CDMO 플랫폼의 재평가</h5>
                        <p class="text-sm text-gray-400">AI가 후보물질을 폭발적으로 쏟아내면, 이를 실제로 합성하고 테스트할 위탁개발생산(CDMO) 수요가 급증합니다. AI 플랫폼과 직접 연결된 자동화 CDMO 인프라를 갖춘 기업의 실적 상단이 열릴 것입니다.</p>
                    </div>
                    <div class="p-4 bg-black/30 rounded-lg border border-gray-700">
                        <h5 class="font-bold text-fuchsia-300 mb-1">3. M&A 슈퍼 사이클의 도래</h5>
                        <p class="text-sm text-gray-400">특허 절벽에 직면한 전통 빅파마들은 생존을 위해 AI 신약 개발 벤처들을 공격적으로 인수할 수밖에 없습니다. 이미 파이프라인 개념 증명(PoC)을 마친 중소형 AI-Bio 텍들은 막대한 프리미엄을 받고 인수될 가능성이 큽니다.</p>
                    </div>
                </div>
            </div>
        </div>
    </section>

</main>

<footer class="bg-black/50 py-8 text-center text-sm text-gray-500 border-t border-gray-800">
    <p>© 2026 AI-Bio Convergence Analytics. All rights reserved.</p>
</footer>

<script>
const apiKey = "";
const modelName = "gemini-2.5-flash-preview-09-2025";

async function callGeminiApi(prompt) {
    const systemPrompt = "당신은 AI와 바이오 융합 분야의 최고 전문가이자 투자 분석가입니다. 사용자의 질문에 대해 현재 기술 수준, 미래 전망, 그리고 시장의 주가/경제적 영향력을 날카로운 통찰력으로 분석하십시오. 답변은 한국어로 하며, 주요 포인트는 불렛 포인트로 정리하여 읽기 쉽게 만드십시오. 전문 용어와 수치 데이터를 적절히 섞어 신뢰감을 주되, 문체는 세련되게 유지하십시오.";
    
    let retries = 0;
    const maxRetries = 5;
    
    while (retries <= maxRetries) {
        try {
            const response = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${modelName}:generateContent?key=${apiKey}`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    contents: [{ parts: [{ text: prompt }] }],
                    systemInstruction: { parts: [{ text: systemPrompt }] }
                })
            });

            if (!response.ok) throw new Error("API 요청 실패");

            const data = await response.json();
            return data.candidates?.[0]?.content?.parts?.[0]?.text;
        } catch (error) {
            if (retries === maxRetries) throw error;
            const delay = Math.pow(2, retries) * 1000;
            await new Promise(res => setTimeout(res, delay));
            retries++;
        }
    }
}

async function analyzeAiBio() {
    const query = document.getElementById('aiQuery').value;
    if (!query.trim()) return;

    const analyzeBtn = document.getElementById('analyzeBtn');
    const loadingBox = document.getElementById('loadingBox');
    const resultBox = document.getElementById('resultBox');
    const analysisContent = document.getElementById('analysisContent');
    const errorBox = document.getElementById('errorBox');

    analyzeBtn.disabled = true;
    loadingBox.classList.remove('hidden');
    resultBox.classList.add('hidden');
    errorBox.classList.add('hidden');
    analysisContent.innerHTML = "";

    try {
        const result = await callGeminiApi(query);
        const formattedResult = result
            .split('\n')
            .map(line => {
                if (line.startsWith('#')) return `<h4 class="text-xl font-bold text-cyan-400 mt-4">${line.replace(/#/g, '')}</h4>`;
                if (line.startsWith('*') || line.startsWith('-')) return `<li class="ml-4 text-gray-300">${line.substring(1)}</li>`;
                return `<p>${line}</p>`;
            })
            .join('');

        analysisContent.innerHTML = formattedResult;
        resultBox.classList.remove('hidden');
    } catch (error) {
        errorBox.innerText = "분석 중 오류가 발생했습니다. 잠시 후 다시 시도해 주세요.";
        errorBox.classList.remove('hidden');
    } finally {
        analyzeBtn.disabled = false;
        loadingBox.classList.add('hidden');
    }
}

const wrapLabel = (label, maxLength = 16) => {
    if (label.length <= maxLength) return label;
    const words = label.split(' ');
    const lines = [];
    let currentLine = words[0];
    for (let i = 1; i < words.length; i++) {
        if (currentLine.length + words[i].length + 1 <= maxLength) {
            currentLine += ' ' + words[i];
        } else {
            lines.push(currentLine);
            currentLine = words[i];
        }
    }
    lines.push(currentLine);
    return lines;
};

const customTooltipConfig = {
    tooltip: {
        backgroundColor: 'rgba(15, 23, 42, 0.9)',
        titleFont: { size: 14, family: 'Pretendard' },
        bodyFont: { size: 13, family: 'Pretendard' },
        borderColor: 'rgba(6, 182, 212, 0.5)',
        borderWidth: 1,
        padding: 10,
        callbacks: {
            title: function(tooltipItems) {
                const item = tooltipItems[0];
                let label = item.chart.data.labels[item.dataIndex];
                if (Array.isArray(label)) {
                    return label.join(' ');
                } else {
                    return label;
                }
            }
        }
    }
};

const setupCharts = () => {
    Chart.defaults.color = '#94A3B8';
    Chart.defaults.font.family = 'Pretendard';

    const ctxGenome = document.getElementById('genomeCostChart').getContext('2d');
    new Chart(ctxGenome, {
        type: 'line',
        data: {
            labels: ['2001', '2005', '2010', '2015', '2020', '2025 (Est)'],
            datasets: [{
                label: '시퀀싱 비용 (USD)',
                data: [100000000, 10000000, 50000, 1500, 300, 100],
                borderColor: '#06B6D4',
                backgroundColor: 'rgba(6, 182, 212, 0.1)',
                borderWidth: 3,
                tension: 0.4,
                fill: true,
                pointBackgroundColor: '#EC4899',
                pointRadius: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    type: 'logarithmic',
                    grid: { color: 'rgba(255, 255, 255, 0.05)' }
                },
                x: {
                    grid: { display: false }
                }
            },
            plugins: {
                legend: { display: false },
                ...customTooltipConfig
            }
        }
    });

    const ctxCostTime = document.getElementById('costTimeChart').getContext('2d');
    const ctLabels = ['전통적 신약 개발 방식 (비용 및 시간)', 'AI 주도 신약 개발 방식 (비용 및 시간)'].map(l => wrapLabel(l, 16));
    new Chart(ctxCostTime, {
        type: 'bar',
        data: {
            labels: ctLabels,
            datasets: [
                {
                    label: '소요 비용 (억 달러)',
                    data: [25, 8],
                    backgroundColor: '#8B5CF6',
                    borderRadius: 6
                },
                {
                    label: '소요 시간 (년)',
                    data: [12, 4],
                    backgroundColor: '#10B981',
                    borderRadius: 6
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    beginAtZero: true,
                    grid: { color: 'rgba(255, 255, 255, 0.05)' }
                },
                x: {
                    grid: { display: false }
                }
            },
            plugins: {
                legend: { position: 'bottom', labels: { color: '#E2E8F0' } },
                ...customTooltipConfig
            }
        }
    });

    const ctxApp = document.getElementById('applicationAreaChart').getContext('2d');
    const appLabels = ['신약 후보물질 탐색', '정밀 진단 및 예측', '유전체 데이터 분석', '맞춤형 의료 설계', '임상시험 최적화'].map(l => wrapLabel(l, 16));
    new Chart(ctxApp, {
        type: 'doughnut',
        data: {
            labels: appLabels,
            datasets: [{
                data: [45, 20, 15, 12, 8],
                backgroundColor: [
                    '#06B6D4',
                    '#8B5CF6',
                    '#EC4899',
                    '#10B981',
                    '#F59E0B'
                ],
                borderWidth: 0,
                hoverOffset: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: '70%',
            plugins: {
                legend: { position: 'right', labels: { color: '#E2E8F0', padding: 20 } },
                ...customTooltipConfig
            }
        }
    });

    const ctxStock = document.getElementById('stockIndexChart').getContext('2d');
    new Chart(ctxStock, {
        type: 'line',
        data: {
            labels: ['2020', '2021', '2022', '2023', '2024', '2025', '2026'],
            datasets: [
                {
                    label: 'AI-Bio 융합 테마 인덱스 (가상)',
                    data: [100, 130, 110, 180, 250, 340, 480],
                    borderColor: '#EC4899',
                    backgroundColor: 'transparent',
                    borderWidth: 3,
                    tension: 0.3,
                    pointBackgroundColor: '#EC4899'
                },
                {
                    label: '전통 제약/바이오 ETF 벤치마크',
                    data: [100, 105, 95, 102, 115, 125, 135],
                    borderColor: '#64748B',
                    borderDash: [5, 5],
                    backgroundColor: 'transparent',
                    borderWidth: 2,
                    tension: 0.3,
                    pointBackgroundColor: '#64748B'
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: {
                mode: 'index',
                intersect: false,
            },
            scales: {
                y: {
                    beginAtZero: false,
                    grid: { color: 'rgba(255, 255, 255, 0.05)' }
                },
                x: {
                    grid: { display: false }
                }
            },
            plugins: {
                legend: { position: 'bottom', labels: { color: '#E2E8F0' } },
                ...customTooltipConfig
            }
        }
    });
};

window.onload = function () {
    setupCharts();
}
</script>
</body>
</html>