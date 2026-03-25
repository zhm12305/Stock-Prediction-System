<template>
  <div class="sentiment-analysis-container">
    <div class="feature-header">
      <h1>💭 市场情绪分析</h1>
      <p class="subtitle">基于新闻和社交媒体的智能情绪识别</p>
    </div>
    
    <div class="coming-soon">
      <div class="coming-soon-content">
        <div class="icon">🧠</div>
        <h2>AI情绪引擎训练中</h2>
        <p>我们的情绪分析AI正在学习市场语言，即将为您提供：</p>
        
        <div class="features-list">
          <div class="feature-item">
            <span class="feature-icon">📰</span>
            <div class="feature-text">
              <h4>新闻情绪指数</h4>
              <p>实时分析财经新闻的情绪倾向</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">📱</span>
            <div class="feature-text">
              <h4>社交媒体热度</h4>
              <p>监控社交平台的讨论热度和观点</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">📊</span>
            <div class="feature-text">
              <h4>情绪-股价关联</h4>
              <p>分析市场情绪与股价走势的关系</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">⚠️</span>
            <div class="feature-text">
              <h4>舆情预警系统</h4>
              <p>及时发现负面舆情和市场风险</p>
            </div>
          </div>
        </div>
        
        <div class="demo-sentiment">
          <h3>📈 情绪分析预览</h3>
          <div class="sentiment-dashboard">
            <div class="sentiment-meter">
              <div class="meter-title">市场情绪指数</div>
              <div class="meter-gauge">
                <div class="gauge-arc"></div>
                <div class="gauge-needle" style="transform: rotate(15deg)"></div>
                <div class="gauge-value">72</div>
              </div>
              <div class="meter-label">乐观</div>
            </div>
            
            <div class="sentiment-trends">
              <div class="trend-item positive">
                <span class="trend-icon">📈</span>
                <span class="trend-text">正面新闻</span>
                <span class="trend-count">156</span>
              </div>
              <div class="trend-item neutral">
                <span class="trend-icon">📊</span>
                <span class="trend-text">中性报道</span>
                <span class="trend-count">89</span>
              </div>
              <div class="trend-item negative">
                <span class="trend-icon">📉</span>
                <span class="trend-text">负面消息</span>
                <span class="trend-count">23</span>
              </div>
            </div>
          </div>
        </div>
        
        <div class="notify-section">
          <h3>🔔 内测邀请</h3>
          <p>申请参与市场情绪分析功能的内测体验</p>
          <div class="notify-form">
            <input type="email" placeholder="邮箱地址" v-model="email">
            <button @click="applyBeta" class="notify-btn">申请内测</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'SentimentAnalysis',
  data() {
    return {
      email: ''
    }
  },
  methods: {
    applyBeta() {
      if (!this.email) {
        alert('请输入邮箱地址')
        return
      }
      alert('内测申请已提交！')
      this.email = ''
    }
  },
  mounted() {
    document.title = '市场情绪分析 - 开发中'
  }
}
</script>

<style scoped>
.sentiment-analysis-container {
  padding: 20px;
  background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
  min-height: 100vh;
  color: #333;
}

.feature-header {
  text-align: center;
  color: white;
  margin-bottom: 40px;
}

.feature-header h1 {
  font-size: 2.5rem;
  margin: 0 0 10px 0;
}

.subtitle {
  font-size: 1.2rem;
  opacity: 0.9;
  margin: 0;
}

.coming-soon {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 60vh;
}

.coming-soon-content {
  background: white;
  border-radius: 20px;
  padding: 50px;
  max-width: 900px;
  width: 100%;
  box-shadow: 0 20px 60px rgba(0,0,0,0.2);
  text-align: center;
}

.icon {
  font-size: 4rem;
  margin-bottom: 20px;
}

.features-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 25px;
  margin: 40px 0;
  text-align: left;
}

.feature-item {
  display: flex;
  align-items: flex-start;
  gap: 15px;
  padding: 20px;
  background: #f8f9fa;
  border-radius: 12px;
  border-left: 4px solid #4facfe;
}

.feature-icon {
  font-size: 2rem;
  flex-shrink: 0;
}

.demo-sentiment {
  background: #f8f9fa;
  border-radius: 12px;
  padding: 30px;
  margin: 40px 0;
}

.sentiment-dashboard {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 30px;
  align-items: center;
}

.sentiment-meter {
  text-align: center;
}

.meter-gauge {
  position: relative;
  width: 150px;
  height: 75px;
  margin: 20px auto;
}

.gauge-arc {
  width: 150px;
  height: 75px;
  border: 8px solid #e9ecef;
  border-bottom: none;
  border-radius: 150px 150px 0 0;
  position: relative;
}

.gauge-arc::after {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 60%;
  height: 100%;
  border: 8px solid #4facfe;
  border-bottom: none;
  border-right: none;
  border-radius: 150px 0 0 0;
}

.gauge-value {
  position: absolute;
  bottom: -10px;
  left: 50%;
  transform: translateX(-50%);
  font-size: 2rem;
  font-weight: bold;
  color: #4facfe;
}

.sentiment-trends {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.trend-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 15px 20px;
  background: white;
  border-radius: 12px;
  box-shadow: 0 5px 15px rgba(0,0,0,0.1);
}

.trend-item.positive {
  border-left: 4px solid #28a745;
}

.trend-item.neutral {
  border-left: 4px solid #ffc107;
}

.trend-item.negative {
  border-left: 4px solid #dc3545;
}

.trend-count {
  font-weight: bold;
  font-size: 1.2rem;
}

.notify-section {
  background: #f8f9fa;
  border-radius: 12px;
  padding: 30px;
  margin-top: 30px;
}

.notify-form {
  display: flex;
  gap: 10px;
  justify-content: center;
  flex-wrap: wrap;
}

.notify-form input {
  padding: 12px 16px;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 1rem;
  min-width: 250px;
  flex: 1;
  max-width: 300px;
}

.notify-btn {
  padding: 12px 24px;
  background: #4facfe;
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.3s;
}

.notify-btn:hover {
  background: #2196f3;
  transform: translateY(-2px);
}

@media (max-width: 768px) {
  .coming-soon-content {
    padding: 30px 20px;
    margin: 20px;
  }
  
  .features-list {
    grid-template-columns: 1fr;
  }
  
  .sentiment-dashboard {
    grid-template-columns: 1fr;
    gap: 20px;
  }
  
  .notify-form {
    flex-direction: column;
    align-items: center;
  }
  
  .notify-form input {
    width: 100%;
    max-width: 100%;
  }
}
</style>
