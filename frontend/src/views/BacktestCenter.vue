<template>
  <div class="backtest-center-container">
    <div class="feature-header">
      <h1>⏱️ 策略回测中心</h1>
      <p class="subtitle">历史数据验证交易策略的有效性</p>
    </div>
    
    <div class="coming-soon">
      <div class="coming-soon-content">
        <div class="icon">⚙️</div>
        <h2>功能开发中</h2>
        <p>专业级策略回测平台即将上线，为您提供：</p>
        
        <div class="features-list">
          <div class="feature-item">
            <span class="feature-icon">📊</span>
            <div class="feature-text">
              <h4>多策略回测对比</h4>
              <p>同时测试多种交易策略，直观对比性能表现</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">📈</span>
            <div class="feature-text">
              <h4>详细绩效分析</h4>
              <p>夏普比率、最大回撤、胜率等全面绩效指标</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">🎯</span>
            <div class="feature-text">
              <h4>参数优化</h4>
              <p>自动寻找策略的最优参数组合</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">📊</span>
            <div class="feature-text">
              <h4>资金曲线分析</h4>
              <p>可视化策略的历史收益曲线和风险控制效果</p>
            </div>
          </div>
        </div>
        
        <div class="demo-section">
          <h3>📈 回测报告预览</h3>
          <div class="demo-report">
            <div class="demo-metrics">
              <div class="metric-item">
                <div class="metric-value">+23.5%</div>
                <div class="metric-label">总收益率</div>
              </div>
              <div class="metric-item">
                <div class="metric-value">1.42</div>
                <div class="metric-label">夏普比率</div>
              </div>
              <div class="metric-item">
                <div class="metric-value">-8.3%</div>
                <div class="metric-label">最大回撤</div>
              </div>
              <div class="metric-item">
                <div class="metric-value">62.5%</div>
                <div class="metric-label">胜率</div>
              </div>
            </div>
            
            <div class="demo-chart">
              <div class="chart-title">策略收益曲线</div>
              <div class="chart-placeholder">
                <svg width="100%" height="150" viewBox="0 0 300 150">
                  <path d="M 20 130 Q 50 120 80 110 T 140 100 T 200 90 T 260 80" 
                        stroke="#11998e" stroke-width="3" fill="none"/>
                  <path d="M 20 135 Q 50 130 80 125 T 140 115 T 200 105 T 260 95" 
                        stroke="#e74c3c" stroke-width="2" fill="none" stroke-dasharray="5,5"/>
                </svg>
                <div class="chart-legend">
                  <span class="legend-item">
                    <span class="legend-color strategy"></span>策略收益
                  </span>
                  <span class="legend-item">
                    <span class="legend-color benchmark"></span>基准收益
                  </span>
                </div>
              </div>
            </div>
          </div>
        </div>
        
        <div class="notify-section">
          <h3>🚀 内测申请</h3>
          <p>成为首批内测用户，提前体验策略回测功能</p>
          <div class="notify-form">
            <input type="email" placeholder="请输入邮箱地址" v-model="email">
            <button @click="applyBeta" class="notify-btn">申请内测</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'BacktestCenter',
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
      alert('内测申请提交成功！我们会尽快联系您')
      this.email = ''
    }
  },
  mounted() {
    document.title = '策略回测中心 - 开发中'
  }
}
</script>

<style scoped>
.backtest-center-container {
  padding: 20px;
  background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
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
  max-width: 1000px;
  width: 100%;
  box-shadow: 0 20px 60px rgba(0,0,0,0.2);
  text-align: center;
}

.icon {
  font-size: 4rem;
  margin-bottom: 20px;
}

.coming-soon-content h2 {
  color: #333;
  margin-bottom: 20px;
  font-size: 2rem;
}

.coming-soon-content > p {
  color: #666;
  font-size: 1.1rem;
  margin-bottom: 40px;
}

.features-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 25px;
  margin-bottom: 40px;
  text-align: left;
}

.feature-item {
  display: flex;
  align-items: flex-start;
  gap: 15px;
  padding: 20px;
  background: #f8f9fa;
  border-radius: 12px;
  border-left: 4px solid #f5576c;
}

.feature-icon {
  font-size: 2rem;
  flex-shrink: 0;
}

.feature-text h4 {
  margin: 0 0 8px 0;
  color: #333;
  font-size: 1.1rem;
}

.feature-text p {
  margin: 0;
  color: #666;
  font-size: 0.9rem;
  line-height: 1.5;
}

.demo-section {
  background: #f8f9fa;
  border-radius: 12px;
  padding: 30px;
  margin: 40px 0;
}

.demo-section h3 {
  color: #333;
  margin: 0 0 25px 0;
}

.demo-report {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 30px;
  align-items: center;
}

.demo-metrics {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20px;
}

.metric-item {
  text-align: center;
  padding: 20px;
  background: white;
  border-radius: 12px;
  box-shadow: 0 5px 15px rgba(0,0,0,0.1);
}

.metric-value {
  font-size: 1.8rem;
  font-weight: bold;
  color: #f5576c;
  margin-bottom: 8px;
}

.metric-label {
  font-size: 0.9rem;
  color: #666;
}

.demo-chart {
  background: white;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 5px 15px rgba(0,0,0,0.1);
}

.chart-title {
  text-align: center;
  font-weight: bold;
  color: #333;
  margin-bottom: 15px;
}

.chart-placeholder {
  position: relative;
}

.chart-legend {
  display: flex;
  justify-content: center;
  gap: 20px;
  margin-top: 10px;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.9rem;
  color: #666;
}

.legend-color {
  width: 12px;
  height: 3px;
  border-radius: 2px;
}

.legend-color.strategy {
  background: #11998e;
}

.legend-color.benchmark {
  background: #e74c3c;
}

.notify-section {
  background: #f8f9fa;
  border-radius: 12px;
  padding: 30px;
  margin-top: 30px;
}

.notify-section h3 {
  color: #333;
  margin: 0 0 15px 0;
}

.notify-section > p {
  color: #666;
  margin-bottom: 20px;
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
  background: #f5576c;
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.3s;
}

.notify-btn:hover {
  background: #e74c3c;
  transform: translateY(-2px);
}

@media (max-width: 768px) {
  .coming-soon-content {
    padding: 30px 20px;
    margin: 20px;
  }
  
  .feature-header h1 {
    font-size: 2rem;
  }
  
  .features-list {
    grid-template-columns: 1fr;
    gap: 20px;
  }
  
  .demo-report {
    grid-template-columns: 1fr;
    gap: 20px;
  }
  
  .demo-metrics {
    grid-template-columns: repeat(2, 1fr);
    gap: 15px;
  }
  
  .notify-form {
    flex-direction: column;
    align-items: center;
  }
  
  .notify-form input {
    min-width: auto;
    width: 100%;
    max-width: 100%;
  }
}
</style>
