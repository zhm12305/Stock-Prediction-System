<template>
  <div class="alert-system-container">
    <div class="feature-header">
      <h1>🚨 实时预警系统</h1>
      <p class="subtitle">7×24小时智能监控，第一时间捕获交易机会</p>
    </div>
    
    <div class="coming-soon">
      <div class="coming-soon-content">
        <div class="icon">⏰</div>
        <h2>功能开发中</h2>
        <p>智能预警系统正在开发中，即将为您提供：</p>
        
        <div class="features-list">
          <div class="feature-item">
            <span class="feature-icon">📈</span>
            <div class="feature-text">
              <h4>价格突破预警</h4>
              <p>监控关键价格位，及时捕获突破机会</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">🔄</span>
            <div class="feature-text">
              <h4>趋势反转信号</h4>
              <p>基于技术指标识别趋势转换点</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">📊</span>
            <div class="feature-text">
              <h4>成交量异常预警</h4>
              <p>检测异常成交量变化，发现潜在机会</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">⚙️</span>
            <div class="feature-text">
              <h4>自定义预警条件</h4>
              <p>灵活设置个性化预警规则和阈值</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">📱</span>
            <div class="feature-text">
              <h4>多渠道通知</h4>
              <p>支持邮件、短信、微信等多种通知方式</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">🤖</span>
            <div class="feature-text">
              <h4>AI智能筛选</h4>
              <p>机器学习算法过滤噪音，提高预警质量</p>
            </div>
          </div>
        </div>
        
        <div class="demo-section">
          <h3>🔔 预警界面预览</h3>
          <div class="demo-interface">
            <div class="demo-alerts">
              <div class="demo-alert buy">
                <div class="alert-icon">🟢</div>
                <div class="alert-content">
                  <div class="alert-title">买入机会 - 宁德时代</div>
                  <div class="alert-message">价格突破20日均线，成交量放大150%</div>
                  <div class="alert-time">2分钟前</div>
                </div>
                <div class="alert-action">
                  <button class="action-btn">查看详情</button>
                </div>
              </div>
              
              <div class="demo-alert sell">
                <div class="alert-icon">🔴</div>
                <div class="alert-content">
                  <div class="alert-title">风险提醒 - 东方财富</div>
                  <div class="alert-message">RSI指标超买，建议关注回调风险</div>
                  <div class="alert-time">5分钟前</div>
                </div>
                <div class="alert-action">
                  <button class="action-btn">查看详情</button>
                </div>
              </div>
              
              <div class="demo-alert warning">
                <div class="alert-icon">⚠️</div>
                <div class="alert-content">
                  <div class="alert-title">异常监控 - 阳光电源</div>
                  <div class="alert-message">盘前成交量异常增大，请关注重要消息</div>
                  <div class="alert-time">8分钟前</div>
                </div>
                <div class="alert-action">
                  <button class="action-btn">查看详情</button>
                </div>
              </div>
            </div>
            
            <div class="demo-stats">
              <div class="stat-card">
                <div class="stat-number">24</div>
                <div class="stat-label">今日预警</div>
              </div>
              <div class="stat-card">
                <div class="stat-number">78%</div>
                <div class="stat-label">预警准确率</div>
              </div>
              <div class="stat-card">
                <div class="stat-number">12</div>
                <div class="stat-label">监控股票</div>
              </div>
            </div>
          </div>
        </div>
        
        <div class="notify-section">
          <h3>🔔 预警体验申请</h3>
          <p>申请成为内测用户，抢先体验智能预警功能</p>
          <div class="notify-form">
            <input type="email" placeholder="请输入邮箱地址" v-model="email">
            <input type="tel" placeholder="手机号（用于短信预警测试）" v-model="phone">
            <button @click="applyAlert" class="notify-btn">申请体验</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AlertSystem',
  data() {
    return {
      email: '',
      phone: ''
    }
  },
  methods: {
    applyAlert() {
      if (!this.email || !this.phone) {
        alert('请填写完整的联系信息')
        return
      }
      alert('申请已提交！我们会尽快为您开通预警体验权限')
      this.email = ''
      this.phone = ''
    }
  },
  mounted() {
    document.title = '实时预警系统 - 开发中'
  }
}
</script>

<style scoped>
.alert-system-container {
  padding: 20px;
  background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 50%, #fecfef 100%);
  min-height: 100vh;
  color: #333;
}

.feature-header {
  text-align: center;
  color: #333;
  margin-bottom: 40px;
}

.feature-header h1 {
  font-size: 2.5rem;
  margin: 0 0 10px 0;
  color: #e91e63;
}

.subtitle {
  font-size: 1.2rem;
  opacity: 0.8;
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
  max-width: 1100px;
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
  border-left: 4px solid #e91e63;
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

.demo-interface {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 30px;
  align-items: start;
}

.demo-alerts {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.demo-alert {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 20px;
  background: white;
  border-radius: 12px;
  box-shadow: 0 5px 15px rgba(0,0,0,0.1);
  border-left: 4px solid;
}

.demo-alert.buy {
  border-color: #28a745;
}

.demo-alert.sell {
  border-color: #dc3545;
}

.demo-alert.warning {
  border-color: #ffc107;
}

.alert-icon {
  font-size: 1.5rem;
  flex-shrink: 0;
}

.alert-content {
  flex: 1;
  text-align: left;
}

.alert-title {
  font-weight: bold;
  color: #333;
  margin-bottom: 5px;
}

.alert-message {
  color: #666;
  font-size: 0.9rem;
  margin-bottom: 5px;
}

.alert-time {
  color: #999;
  font-size: 0.8rem;
}

.action-btn {
  padding: 8px 16px;
  border: 1px solid #e91e63;
  border-radius: 6px;
  background: white;
  color: #e91e63;
  cursor: pointer;
  font-size: 0.9rem;
  transition: all 0.3s;
}

.action-btn:hover {
  background: #e91e63;
  color: white;
}

.demo-stats {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.stat-card {
  text-align: center;
  padding: 25px;
  background: white;
  border-radius: 12px;
  box-shadow: 0 5px 15px rgba(0,0,0,0.1);
}

.stat-number {
  font-size: 2.5rem;
  font-weight: bold;
  color: #e91e63;
  margin-bottom: 8px;
}

.stat-label {
  color: #666;
  font-size: 0.9rem;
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
  min-width: 200px;
  flex: 1;
  max-width: 250px;
}

.notify-btn {
  padding: 12px 24px;
  background: #e91e63;
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.3s;
}

.notify-btn:hover {
  background: #c2185b;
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
  
  .demo-interface {
    grid-template-columns: 1fr;
    gap: 20px;
  }
  
  .demo-stats {
    flex-direction: row;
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
