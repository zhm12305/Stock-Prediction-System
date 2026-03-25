<template>
  <div class="ai-analyst-container">
    <div class="feature-header">
      <h1>📝 AI智能分析师</h1>
      <p class="subtitle">人工智能驱动的专业投资分析报告生成</p>
    </div>
    
    <div class="coming-soon">
      <div class="coming-soon-content">
        <div class="icon">🤖</div>
        <h2>AI大脑升级中</h2>
        <p>我们的AI分析师正在接受专业训练，即将为您提供：</p>
        
        <div class="features-list">
          <div class="feature-item">
            <span class="feature-icon">📊</span>
            <div class="feature-text">
              <h4>基本面深度分析</h4>
              <p>自动分析财务数据、行业地位、竞争优势</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">📈</span>
            <div class="feature-text">
              <h4>技术面综合研判</h4>
              <p>整合多种技术指标，给出专业技术分析</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">🎯</span>
            <div class="feature-text">
              <h4>投资建议生成</h4>
              <p>基于多维度分析，提供个性化投资建议</p>
            </div>
          </div>
          
          <div class="feature-item">
            <span class="feature-icon">📋</span>
            <div class="feature-text">
              <h4>专业报告导出</h4>
              <p>生成PDF格式的专业分析报告</p>
            </div>
          </div>
        </div>
        
        <div class="demo-section">
          <h3>📄 AI分析报告预览</h3>
          <div class="report-preview">
            <div class="report-header">
              <div class="report-title">
                <h4>宁德时代(300750) - AI智能分析报告</h4>
                <div class="report-date">生成时间: 2024-12-03 09:30</div>
              </div>
              <div class="report-rating">
                <div class="rating-score">85</div>
                <div class="rating-label">综合评分</div>
                <div class="rating-recommendation">建议买入</div>
              </div>
            </div>
            
            <div class="report-sections">
              <div class="report-section">
                <h5>💰 基本面分析</h5>
                <p>公司作为全球动力电池龙头，在新能源汽车快速发展的背景下...</p>
                <div class="metrics">
                  <span class="metric">PE: 25.6</span>
                  <span class="metric">ROE: 18.2%</span>
                  <span class="metric">营收增长: 35%</span>
                </div>
              </div>
              
              <div class="report-section">
                <h5>📊 技术面分析</h5>
                <p>当前价格突破关键阻力位，成交量配合良好，技术指标显示...</p>
                <div class="technical-signals">
                  <span class="signal bullish">多头排列</span>
                  <span class="signal neutral">RSI正常</span>
                  <span class="signal bullish">量价齐升</span>
                </div>
              </div>
              
              <div class="report-section">
                <h5>🎯 投资建议</h5>
                <p>建议在当前价位附近分批建仓，目标价位32元，止损价位25元...</p>
                <div class="recommendation">
                  <span class="rec-item">目标价: ¥32.00</span>
                  <span class="rec-item">止损价: ¥25.00</span>
                  <span class="rec-item">预期收益: 15%</span>
                </div>
              </div>
            </div>
            
            <div class="report-footer">
              <div class="ai-signature">
                <span class="ai-icon">🤖</span>
                <span>AI智能分析师</span>
              </div>
              <div class="report-actions">
                <button class="preview-btn">完整报告</button>
                <button class="download-btn">下载PDF</button>
              </div>
            </div>
          </div>
        </div>
        
        <div class="training-progress">
          <h3>🧠 AI训练进度</h3>
          <div class="training-items">
            <div class="training-item completed">
              <div class="training-icon">✅</div>
              <div class="training-content">
                <h4>金融知识库构建</h4>
                <p>已完成10万+专业文献学习</p>
              </div>
              <div class="training-progress-bar">
                <div class="progress-fill" style="width: 100%"></div>
              </div>
            </div>
            
            <div class="training-item in-progress">
              <div class="training-icon">🔄</div>
              <div class="training-content">
                <h4>市场数据分析训练</h4>
                <p>正在学习历史市场数据</p>
              </div>
              <div class="training-progress-bar">
                <div class="progress-fill" style="width: 75%"></div>
              </div>
            </div>
            
            <div class="training-item pending">
              <div class="training-icon">⏳</div>
              <div class="training-content">
                <h4>多语言报告生成</h4>
                <p>即将开始训练</p>
              </div>
              <div class="training-progress-bar">
                <div class="progress-fill" style="width: 0%"></div>
              </div>
            </div>
          </div>
        </div>
        
        <div class="notify-section">
          <h3>🚀 抢鲜体验</h3>
          <p>成为AI分析师的首批用户，获得专属分析报告</p>
          <div class="notify-form">
            <input type="email" placeholder="请输入邮箱地址" v-model="email">
            <select v-model="reportType">
              <option value="">选择关注板块</option>
              <option value="tech">科技股</option>
              <option value="energy">新能源</option>
              <option value="finance">金融</option>
              <option value="healthcare">医药</option>
            </select>
            <button @click="requestEarlyAccess" class="notify-btn">申请体验</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AIAnalyst',
  data() {
    return {
      email: '',
      reportType: ''
    }
  },
  methods: {
    requestEarlyAccess() {
      if (!this.email || !this.reportType) {
        alert('请填写完整信息')
        return
      }
      alert('申请成功！我们会优先为您开通AI分析师功能')
      this.email = ''
      this.reportType = ''
    }
  },
  mounted() {
    document.title = 'AI智能分析师 - 开发中'
  }
}
</script>

<style scoped>
.ai-analyst-container {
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
  max-width: 1200px;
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

.report-preview {
  background: white;
  border-radius: 12px;
  padding: 30px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
  text-align: left;
}

.report-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 25px;
  padding-bottom: 20px;
  border-bottom: 2px solid #f8f9fa;
}

.report-title h4 {
  margin: 0 0 8px 0;
  color: #333;
  font-size: 1.3rem;
}

.report-date {
  color: #666;
  font-size: 0.9rem;
}

.report-rating {
  text-align: center;
  padding: 20px;
  background: #f8f9fa;
  border-radius: 12px;
  min-width: 120px;
}

.rating-score {
  font-size: 2.5rem;
  font-weight: bold;
  color: #28a745;
  margin-bottom: 5px;
}

.rating-label {
  font-size: 0.8rem;
  color: #666;
  margin-bottom: 5px;
}

.rating-recommendation {
  background: #28a745;
  color: white;
  padding: 4px 12px;
  border-radius: 15px;
  font-size: 0.8rem;
  font-weight: bold;
}

.report-sections {
  display: grid;
  gap: 25px;
  margin-bottom: 25px;
}

.report-section {
  padding: 20px;
  background: #f8f9fa;
  border-radius: 12px;
}

.report-section h5 {
  margin: 0 0 12px 0;
  color: #333;
  font-size: 1.1rem;
}

.report-section p {
  color: #666;
  line-height: 1.6;
  margin-bottom: 15px;
}

.metrics {
  display: flex;
  gap: 15px;
  flex-wrap: wrap;
}

.metric {
  background: white;
  padding: 8px 12px;
  border-radius: 8px;
  font-size: 0.9rem;
  font-weight: 600;
  color: #667eea;
}

.technical-signals {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}

.signal {
  padding: 6px 12px;
  border-radius: 15px;
  font-size: 0.8rem;
  font-weight: 600;
}

.signal.bullish {
  background: rgba(40,167,69,0.2);
  color: #28a745;
}

.signal.neutral {
  background: rgba(255,193,7,0.2);
  color: #ffc107;
}

.recommendation {
  display: flex;
  gap: 15px;
  flex-wrap: wrap;
}

.rec-item {
  background: white;
  padding: 8px 12px;
  border-radius: 8px;
  font-size: 0.9rem;
  font-weight: 600;
  color: #333;
}

.report-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 20px;
  border-top: 2px solid #f8f9fa;
}

.ai-signature {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #666;
  font-style: italic;
}

.ai-icon {
  font-size: 1.2rem;
}

.report-actions {
  display: flex;
  gap: 10px;
}

.preview-btn, .download-btn {
  padding: 10px 20px;
  border: 1px solid #667eea;
  border-radius: 8px;
  background: white;
  color: #667eea;
  cursor: pointer;
  font-size: 0.9rem;
  transition: all 0.3s;
}

.preview-btn:hover, .download-btn:hover {
  background: #667eea;
  color: white;
}

.training-progress {
  background: #f8f9fa;
  border-radius: 12px;
  padding: 30px;
  margin: 40px 0;
}

.training-progress h3 {
  color: #333;
  margin: 0 0 25px 0;
  text-align: center;
}

.training-items {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.training-item {
  display: flex;
  align-items: center;
  gap: 20px;
  padding: 20px;
  background: white;
  border-radius: 12px;
  box-shadow: 0 5px 15px rgba(0,0,0,0.1);
}

.training-icon {
  font-size: 2rem;
  flex-shrink: 0;
}

.training-content {
  flex: 1;
  text-align: left;
}

.training-content h4 {
  margin: 0 0 5px 0;
  color: #333;
}

.training-content p {
  margin: 0;
  color: #666;
  font-size: 0.9rem;
}

.training-progress-bar {
  width: 100px;
  height: 8px;
  background: #e9ecef;
  border-radius: 4px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #667eea, #764ba2);
  border-radius: 4px;
  transition: width 0.3s ease;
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

.notify-form input, .notify-form select {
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
  
  .report-header {
    flex-direction: column;
    gap: 20px;
    align-items: center;
    text-align: center;
  }
  
  .metrics, .technical-signals, .recommendation {
    flex-direction: column;
    align-items: center;
  }
  
  .report-footer {
    flex-direction: column;
    gap: 15px;
    text-align: center;
  }
  
  .training-item {
    flex-direction: column;
    text-align: center;
  }
  
  .notify-form {
    flex-direction: column;
    align-items: center;
  }
  
  .notify-form input, .notify-form select {
    min-width: auto;
    width: 100%;
    max-width: 100%;
  }
}
</style>
