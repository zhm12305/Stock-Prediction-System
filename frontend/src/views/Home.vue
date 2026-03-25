<template>
  <div class="home-container">
    <!-- 欢迎头部区域 -->
    <div class="welcome-header">
      <div class="welcome-content">
        <h1 class="title">欢迎使用股票预测系统</h1>
        <p class="subtitle">基于机器学习的智能股票分析与预测平台</p>
        <div class="feature-tags">
          <span class="tag">实时数据</span>
          <span class="tag">智能预测</span>
          <span class="tag">可视化图表</span>
        </div>
      </div>
    </div>

    <!-- 功能介绍区域 -->
    <div class="features-section">
      <h2 class="section-title">系统功能介绍</h2>
      <div class="feature-cards">
        <div class="feature-card info-card">
          <div class="card-icon">📈</div>
          <h3>股票数据展示</h3>
          <p>实时K线图分析、历史价格走势、技术指标计算</p>
          <div class="card-note">📍 请从下方股票列表选择查看</div>
        </div>

        <div class="feature-card info-card">
          <div class="card-icon">🤖</div>
          <h3>AI智能预测</h3>
          <p>基于机器学习算法，预测股票未来走势</p>
          <div class="card-note">📍 请选择股票后进行预测分析</div>
        </div>

        <div class="feature-card" @click="navigateTo('addMenu', '', '添加股票')">
          <div class="card-icon">➕</div>
          <h3>股票管理</h3>
          <p>添加关注的股票代码，建立个人监控列表</p>
          <div class="card-action">立即添加 →</div>
        </div>

        <div class="feature-card" @click="navigateTo('gengxin', '', '数据更新')">
          <div class="card-icon">🔄</div>
          <h3>数据更新</h3>
          <p>获取最新股票数据，保持数据同步</p>
          <div class="card-action">更新数据 →</div>
        </div>
      </div>
    </div>

    <!-- 使用指南区域 -->
    <div class="quick-start-section">
      <h2 class="section-title">使用指南</h2>
      <div class="quick-start-steps">
        <div class="step">
          <div class="step-number">1</div>
          <div class="step-content">
            <h4>选择股票</h4>
            <p>从下方列表选择要分析的股票</p>
          </div>
        </div>
        <div class="step-arrow">→</div>
        <div class="step">
          <div class="step-number">2</div>
          <div class="step-content">
            <h4>查看数据</h4>
            <p>分析股票的K线图和历史走势</p>
          </div>
        </div>
        <div class="step-arrow">→</div>
        <div class="step">
          <div class="step-number">3</div>
          <div class="step-content">
            <h4>智能预测</h4>
            <p>获取基于AI算法的价格预测</p>
          </div>
        </div>
      </div>
      
      <div class="usage-tips">
        <div class="tip-item">
          💡 <strong>提示：</strong>股票数据和预测功能需要先选择具体的股票
        </div>
        <div class="tip-item">
          🔄 <strong>建议：</strong>定期使用"数据更新"功能保持数据最新
        </div>
      </div>
    </div>

    <!-- 股票选择区域 -->
    <div class="stocks-section">
      <h2 class="section-title">📊 选择股票开始分析</h2>
      <div class="section-subtitle">点击股票查看详细数据，或点击预测按钮进行AI分析</div>
      <div class="stock-list">
        <div class="stock-item" @click="navigateTo('showstoks', '300043', '星辉娱乐')">
          <span class="stock-code">300043</span>
          <span class="stock-name">星辉娱乐</span>
          <span class="view-btn">查看 →</span>
        </div>
        <div class="stock-item" @click="navigateTo('showstoks', '300059', '东方财富')">
          <span class="stock-code">300059</span>
          <span class="stock-name">东方财富</span>
          <span class="view-btn">查看 →</span>
        </div>
        <div class="stock-item" @click="navigateTo('showstoks', '300274', '阳光电源')">
          <span class="stock-code">300274</span>
          <span class="stock-name">阳光电源</span>
          <span class="view-btn">查看 →</span>
        </div>
        <div class="stock-item" @click="navigateTo('showstoks', '300661', '圣邦股份')">
          <span class="stock-code">300661</span>
          <span class="stock-name">圣邦股份</span>
          <span class="view-btn">查看 →</span>
        </div>
        <div class="stock-item" @click="navigateTo('showstoks', '300750', '宁德时代')">
          <span class="stock-code">300750</span>
          <span class="stock-name">宁德时代</span>
          <span class="view-btn">查看 →</span>
        </div>
        
        <!-- 动态股票分析功能区 -->
        <div class="analysis-section">
          <h3>📊 专业分析工具</h3>
          <div class="loading-section" v-if="loadingStocks">
            <p>🔄 加载股票数据中...</p>
          </div>
          <div class="analysis-grid" v-else>
            <div class="analysis-column">
              <h4>🤖 智能预测</h4>
              <div class="predict-buttons">
                <button 
                  class="predict-btn" 
                  v-for="stock in availableStocks" 
                  :key="'predict-' + stock.stokcode"
                  @click="navigateToPredict(stock.stokcode, stock.stokname)"
                >
                  预测 {{stock.stokname}}
                </button>
                <div v-if="availableStocks.length === 0" class="no-stocks">
                  <p>暂无股票数据，请先<a @click="navigateTo('addMenu', {}, '添加股票')" style="color: #fff; text-decoration: underline; cursor: pointer;">添加股票</a></p>
                </div>
              </div>
            </div>
            <div class="analysis-column">
              <h4>🚀 高级图表</h4>
              <div class="chart-buttons">
                <button 
                  class="chart-btn" 
                  v-for="stock in availableStocks" 
                  :key="'chart-' + stock.stokcode"
                  @click="navigateToCharts(stock.stokcode, stock.stokname)"
                >
                  图表 {{stock.stokname}}
                </button>
                <div v-if="availableStocks.length === 0" class="no-stocks">
                  <p>暂无股票数据，请先<a @click="navigateTo('addMenu', {}, '添加股票')" style="color: #fff; text-decoration: underline; cursor: pointer;">添加股票</a></p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import routerSupport from '@/router/routerSupport'

export default {
  name: 'Home',
  data() {
    return {
      currentTime: '',
      availableStocks: [],
      loadingStocks: false,
      timeInterval: null
    }
  },
  methods: {
    navigateTo(page, stockCode = '', title = '') {
      // 使用动态路由函数
      if (stockCode) {
        // 对于需要股票代码的页面，通过query传递参数
        routerSupport.call(this, page + '.vue', { stokcode: stockCode }, title || page);
      } else {
        // 对于不需要参数的页面
        routerSupport.call(this, page + '.vue', {}, title || page);
      }
    },
    
    navigateToPredict(stockCode, stockName) {
      // 专门用于预测页面的导航，传递yuce.vue需要的参数
      routerSupport.call(this, 'yuce.vue', { 
        code: stockCode, 
        name: stockName 
      }, `预测分析 - ${stockName}`);
    },
    
    navigateToCharts(stockCode, stockName) {
      // 导航到高级图表页面
      routerSupport.call(this, 'AdvancedCharts.vue', {
        stokcode: stockCode,
        name: stockName
      }, `高级图表分析 - ${stockName}`);
    },
    
    // 加载可用股票列表
    async loadStocks() {
      try {
        this.loadingStocks = true;
        const url = "http://localhost/com.stoksController!getmenus";
        const response = await this.$axios.get(url);
        this.availableStocks = response.data || [];
      } catch (error) {
        console.error('加载股票数据失败:', error);
        this.availableStocks = [];
      } finally {
        this.loadingStocks = false;
      }
    },
    
    // 更新时间显示
    updateTime() {
      const now = new Date();
      this.currentTime = now.toLocaleString('zh-CN', {
        year: 'numeric',
        month: '2-digit', 
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit'
      });
    }
  },
  
  beforeDestroy() {
    if (this.timeInterval) {
      clearInterval(this.timeInterval);
    }
    this.$root.$off('menuAdded');
    this.$root.$off('menuDeleted');
  },
  mounted() {
    // 设置页面标题
    document.title = '欢迎使用股票预测系统';
    
    // 更新时间显示
    this.updateTime();
    this.timeInterval = setInterval(this.updateTime, 1000);
    
    // 加载股票数据
    this.loadStocks();
    
    // 监听股票添加事件
    this.$root.$on('menuAdded', () => {
      this.loadStocks();
    });
    
    this.$root.$on('menuDeleted', (deletedStock) => {
      console.log('Home: 收到menuDeleted事件，移除股票:', deletedStock);
      // 从可用股票列表中移除被删除的股票
      this.availableStocks = this.availableStocks.filter(stock => stock.stokcode !== deletedStock.stokcode);
    });
  }
}
</script>

<style scoped>
.home-container {
  min-height: calc(100vh - 100px);
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 0;
  margin: 0;
}

.welcome-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 60px 20px;
  text-align: center;
  position: relative;
  overflow: hidden;
}

.welcome-header::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 20"><defs><radialGradient id="a" cx="50%" cy="40%"><stop offset="0%" stop-color="rgba(255,255,255,.1)"/><stop offset="100%" stop-color="rgba(255,255,255,0)"/></radialGradient></defs><circle cx="50" cy="10" r="10" fill="url(%23a)"/></svg>') repeat;
  opacity: 0.1;
}

.welcome-content {
  position: relative;
  z-index: 1;
}

.title {
  font-size: 3rem;
  font-weight: 700;
  margin-bottom: 1rem;
  text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
}

.subtitle {
  font-size: 1.3rem;
  margin-bottom: 2rem;
  opacity: 0.9;
  max-width: 600px;
  margin-left: auto;
  margin-right: auto;
}

.feature-tags {
  display: flex;
  justify-content: center;
  gap: 15px;
  flex-wrap: wrap;
}

.tag {
  background: rgba(255,255,255,0.2);
  padding: 8px 16px;
  border-radius: 25px;
  font-size: 0.9rem;
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255,255,255,0.3);
}

.features-section, .quick-start-section, .stocks-section {
  padding: 50px 20px;
  max-width: 1200px;
  margin: 0 auto;
  background: white;
}

.section-title {
  text-align: center;
  font-size: 2.5rem;
  color: #333;
  margin-bottom: 3rem;
  position: relative;
}

.section-title::after {
  content: '';
  position: absolute;
  bottom: -10px;
  left: 50%;
  transform: translateX(-50%);
  width: 60px;
  height: 4px;
  background: linear-gradient(90deg, #667eea, #764ba2);
  border-radius: 2px;
}

.feature-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 30px;
  margin-bottom: 2rem;
}

.feature-card {
  background: white;
  padding: 40px 30px;
  border-radius: 16px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
  text-align: center;
  transition: all 0.3s ease;
  cursor: pointer;
  border: 2px solid transparent;
  position: relative;
  overflow: hidden;
}

.feature-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(102,126,234,0.1), transparent);
  transition: all 0.6s;
}

.feature-card:hover::before {
  left: 100%;
}

.feature-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 20px 40px rgba(0,0,0,0.15);
  border-color: #667eea;
}

.card-icon {
  font-size: 3rem;
  margin-bottom: 1.5rem;
}

.feature-card h3 {
  font-size: 1.5rem;
  color: #333;
  margin-bottom: 1rem;
  font-weight: 600;
}

.feature-card p {
  color: #666;
  line-height: 1.6;
  margin-bottom: 1.5rem;
}

.card-action {
  color: #667eea;
  font-weight: 600;
  font-size: 1.1rem;
}

.info-card {
  cursor: default !important;
  background: #f8f9fa !important;
  border: 2px dashed #dee2e6 !important;
}

.info-card:hover {
  transform: none !important;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1) !important;
  border-color: #adb5bd !important;
}

.card-note {
  color: #6c757d;
  font-size: 0.9rem;
  font-style: italic;
  margin-top: 10px;
  padding: 8px 12px;
  background: rgba(102,126,234,0.1);
  border-radius: 8px;
  border-left: 3px solid #667eea;
}

.section-subtitle {
  text-align: center;
  color: #666;
  font-size: 1.1rem;
  margin: -20px auto 30px auto;
  max-width: 600px;
  font-style: italic;
}

.usage-tips {
  margin-top: 40px;
  display: flex;
  gap: 20px;
  justify-content: center;
  flex-wrap: wrap;
}

.tip-item {
  background: rgba(255,193,7,0.1);
  padding: 15px 20px;
  border-radius: 10px;
  border-left: 4px solid #ffc107;
  color: #856404;
  font-size: 0.95rem;
  max-width: 300px;
}

.quick-start-steps {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 30px;
  flex-wrap: wrap;
}

.step {
  display: flex;
  align-items: center;
  gap: 15px;
}

.step-number {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: bold;
  font-size: 1.2rem;
}

.step-content h4 {
  margin: 0 0 5px 0;
  color: #333;
  font-size: 1.1rem;
}

.step-content p {
  margin: 0;
  color: #666;
  font-size: 0.9rem;
}

.step-arrow {
  font-size: 1.5rem;
  color: #667eea;
  font-weight: bold;
}

.stock-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 15px;
}

.stock-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 20px;
  background: #f8f9fa;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.3s ease;
  border-left: 4px solid #667eea;
}

.stock-item:hover {
  background: #e3f2fd;
  transform: translateX(5px);
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
}

.stock-code {
  font-weight: bold;
  color: #667eea;
  font-size: 1rem;
}

.stock-name {
  flex: 1;
  margin-left: 15px;
  color: #333;
}

.view-btn {
  color: #667eea;
  font-weight: 600;
  font-size: 0.9rem;
}

.analysis-section {
  grid-column: 1 / -1;
  margin-top: 30px;
  padding: 30px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 15px;
  color: white;
  text-align: center;
}

.analysis-section h3 {
  margin-bottom: 30px;
  font-size: 1.8rem;
}

.analysis-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 40px;
  margin-top: 20px;
}

.analysis-column h4 {
  margin-bottom: 20px;
  font-size: 1.3rem;
  color: rgba(255,255,255,0.9);
}

.predict-buttons, .chart-buttons {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
  justify-content: center;
}

.predict-btn, .chart-btn {
  background: rgba(255,255,255,0.15);
  color: white;
  border: 2px solid rgba(255,255,255,0.3);
  padding: 10px 18px;
  border-radius: 25px;
  cursor: pointer;
  transition: all 0.3s ease;
  font-weight: 600;
  backdrop-filter: blur(10px);
  font-size: 0.9rem;
  margin: 5px;
}

.loading-section {
  padding: 40px;
  text-align: center;
  color: rgba(255,255,255,0.8);
  font-size: 1.1rem;
}

.no-stocks {
  padding: 20px;
  text-align: center;
  color: rgba(255,255,255,0.7);
  font-style: italic;
}

.predict-btn:hover {
  background: rgba(240,147,251,0.3);
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(0,0,0,0.2);
  border-color: rgba(240,147,251,0.5);
}

.chart-btn:hover {
  background: rgba(77,208,225,0.3);
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(0,0,0,0.2);
  border-color: rgba(77,208,225,0.5);
}

@media (max-width: 768px) {
  .analysis-grid {
    grid-template-columns: 1fr;
    gap: 30px;
  }
  
  .predict-buttons, .chart-buttons {
    flex-direction: column;
    align-items: center;
  }
  
  .predict-btn, .chart-btn {
    width: 200px;
  }
}

@media (max-width: 768px) {
  .title {
    font-size: 2rem;
  }
  
  .quick-start-steps {
    flex-direction: column;
  }
  
  .step-arrow {
    transform: rotate(90deg);
  }
  
  .feature-cards {
    grid-template-columns: 1fr;
  }
}
</style>
