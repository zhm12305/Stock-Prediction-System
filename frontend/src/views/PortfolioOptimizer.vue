<template>
  <div class="portfolio-optimizer-container">
    <div class="feature-header">
      <h1>💼 投资组合优化</h1>
      <p class="subtitle">基于现代投资组合理论的智能资产配置</p>
    </div>
    
    <div class="coming-soon">
      <div class="coming-soon-content">
        <div class="icon">🔧</div>
        <h2>功能开发中</h2>
        <p>该功能正在开发中，即将为您提供专业的投资组合优化服务：</p>
        
        <div class="features-list">
          <div class="feature-item">
            <span class="feature-icon">📊</span>
            <div class="feature-text">
              <h4>马科维茨有效前沿</h4>
              <p>构建风险-收益最优边界，找到最佳投资组合</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">⚖️</span>
            <div class="feature-text">
              <h4>风险平价策略</h4>
              <p>基于风险贡献度的资产配置策略</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">🤖</span>
            <div class="feature-text">
              <h4>机器学习资产配置</h4>
              <p>利用ML算法预测最优权重分配</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">🔄</span>
            <div class="feature-text">
              <h4>动态再平衡</h4>
              <p>智能监控和建议组合调整时机</p>
            </div>
          </div>
        </div>
        
        <div class="preview-section">
          <h3>🎯 功能预览</h3>
          <div class="preview-grid">
            <div class="preview-card">
              <h4>📈 效率前沿图</h4>
              <div class="preview-placeholder">
                <div class="chart-placeholder">
                  <div class="axis-y">收益率</div>
                  <div class="chart-area">
                    <div class="efficient-frontier"></div>
                    <div class="optimal-point">●</div>
                  </div>
                  <div class="axis-x">风险</div>
                </div>
              </div>
            </div>
            
            <div class="preview-card">
              <h4>🥧 资产配置饼图</h4>
              <div class="preview-placeholder">
                <div class="pie-chart">
                  <div class="pie-slice slice-1"></div>
                  <div class="pie-slice slice-2"></div>
                  <div class="pie-slice slice-3"></div>
                  <div class="pie-slice slice-4"></div>
                </div>
              </div>
            </div>
          </div>
        </div>
        
        <div class="notify-section">
          <h3>🔔 开发进度通知</h3>
          <p>订阅开发进度，第一时间了解功能上线信息</p>
          <div class="notify-form">
            <input type="email" placeholder="请输入邮箱地址" v-model="email">
            <button @click="subscribeNotification" class="notify-btn">订阅进度</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'PortfolioOptimizer',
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
      alert('订阅成功！我们会及时通知您开发进度')
      this.email = ''
    }
  },
  mounted() {
    document.title = '投资组合优化 - 开发中'
  }
}
</script>

<style scoped>
.portfolio-optimizer-container {
  padding: 20px;
  background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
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
  border-left: 4px solid #11998e;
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

.preview-section {
  background: #f8f9fa;
  border-radius: 12px;
  padding: 30px;
  margin: 40px 0;
}

.preview-section h3 {
  color: #333;
  margin: 0 0 25px 0;
}

.preview-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 30px;
}

.preview-card {
  background: white;
  border-radius: 12px;
  padding: 25px;
  box-shadow: 0 5px 15px rgba(0,0,0,0.1);
}

.preview-card h4 {
  margin: 0 0 20px 0;
  color: #333;
  text-align: center;
}

.preview-placeholder {
  height: 200px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f8f9fa;
  border-radius: 8px;
}

.chart-placeholder {
  position: relative;
  width: 180px;
  height: 140px;
  border: 2px solid #ddd;
  border-radius: 8px;
}

.axis-y {
  position: absolute;
  left: -40px;
  top: 50%;
  transform: rotate(-90deg);
  font-size: 0.8rem;
  color: #666;
}

.axis-x {
  position: absolute;
  bottom: -25px;
  left: 50%;
  transform: translateX(-50%);
  font-size: 0.8rem;
  color: #666;
}

.chart-area {
  position: relative;
  width: 100%;
  height: 100%;
}

.efficient-frontier {
  position: absolute;
  bottom: 20px;
  left: 20px;
  width: 120px;
  height: 80px;
  border: 3px solid #11998e;
  border-radius: 0 100% 0 0;
  border-left: none;
  border-bottom: none;
}

.optimal-point {
  position: absolute;
  bottom: 60px;
  left: 80px;
  color: #e74c3c;
  font-size: 1.5rem;
}

.pie-chart {
  width: 120px;
  height: 120px;
  border-radius: 50%;
  position: relative;
  overflow: hidden;
}

.pie-slice {
  position: absolute;
  width: 50%;
  height: 50%;
  transform-origin: 100% 100%;
}

.slice-1 {
  background: #11998e;
  transform: rotate(0deg);
}

.slice-2 {
  background: #38ef7d;
  transform: rotate(90deg);
}

.slice-3 {
  background: #ffd700;
  transform: rotate(180deg);
}

.slice-4 {
  background: #ff6b6b;
  transform: rotate(270deg);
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
  background: #11998e;
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.3s;
}

.notify-btn:hover {
  background: #0f8577;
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
  
  .preview-grid {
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
