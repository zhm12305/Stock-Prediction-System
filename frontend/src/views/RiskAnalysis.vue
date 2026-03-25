<template>
  <div class="risk-analysis-container">
    <div class="feature-header">
      <h1>⚠️ 智能风险评估</h1>
      <p class="subtitle">基于机器学习的投资风险分析工具</p>
    </div>
    
    <div class="coming-soon">
      <div class="coming-soon-content">
        <div class="icon">🚧</div>
        <h2>功能开发中</h2>
        <p>该功能正在紧张开发中，即将为您提供：</p>
        
        <div class="features-list">
          <div class="feature-item">
            <span class="feature-icon">📊</span>
            <div class="feature-text">
              <h4>VaR风险价值计算</h4>
              <p>基于历史数据和蒙特卡洛模拟的风险量化</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">📈</span>
            <div class="feature-text">
              <h4>波动率预测建模</h4>
              <p>GARCH模型预测未来价格波动率</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">📉</span>
            <div class="feature-text">
              <h4>最大回撤分析</h4>
              <p>识别投资组合的最大风险暴露</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">⚖️</span>
            <div class="feature-text">
              <h4>夏普比率优化</h4>
              <p>风险调整后收益率的智能优化</p>
            </div>
          </div>
        </div>
        
        <div class="notify-section">
          <h3>📱 上线通知</h3>
          <p>留下您的联系方式，功能上线时我们将第一时间通知您</p>
          <div class="notify-form">
            <input type="email" placeholder="请输入邮箱地址" v-model="email">
            <button @click="subscribeNotification" class="notify-btn">订阅通知</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'RiskAnalysis',
  data() {
    return {
      email: ''
    }
  },
  methods: {
    subscribeNotification() {
      if (!this.email) {
        alert('请输入邮箱地址')
        return
      }
      alert('订阅成功！我们会在功能上线时通知您')
      this.email = ''
    }
  },
  mounted() {
    document.title = '智能风险评估 - 开发中'
  }
}
</script>

<style scoped>
.risk-analysis-container {
  padding: 20px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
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
  max-width: 800px;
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
  border-left: 4px solid #667eea;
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
  background: #667eea;
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.3s;
}

.notify-btn:hover {
  background: #5a67d8;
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
