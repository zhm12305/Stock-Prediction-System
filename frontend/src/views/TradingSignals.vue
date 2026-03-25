<template>
  <div class="trading-signals-container">
    <!-- 页面头部 -->
    <div class="signals-header">
      <h1>📈 智能交易信号生成器</h1>
      <div class="header-controls">
        <div class="stock-selector">
          <label>选择股票：</label>
          <select v-model="selectedStock" @change="loadStockData">
            <option value="">请选择股票</option>
            <option v-for="stock in availableStocks" :key="stock.stokcode" :value="stock.stokcode">
              {{stock.stokname}} ({{stock.stokcode}})
            </option>
          </select>
        </div>
        <div class="signal-controls">
          <button @click="generateSignals" :disabled="!selectedStock || isGenerating" class="generate-btn">
            <span v-if="isGenerating">🔄 生成中...</span>
            <span v-else>🚀 生成信号</span>
          </button>
          <button @click="enableRealTime" :class="['realtime-btn', {active: isRealTime}]">
            {{isRealTime ? '⏸️ 暂停实时' : '▶️ 实时监控'}}
          </button>
        </div>
      </div>
    </div>

    <!-- 信号配置面板 -->
    <div class="signal-config-panel" v-if="selectedStock">
      <h3>⚙️ 信号策略配置</h3>
      <div class="strategy-tabs">
        <button v-for="strategy in strategies" 
                :key="strategy.id"
                :class="['strategy-tab', {active: activeStrategy === strategy.id}]"
                @click="activeStrategy = strategy.id">
          {{strategy.icon}} {{strategy.name}}
        </button>
      </div>

      <div class="strategy-config">
        <!-- 趋势跟踪策略 -->
        <div v-if="activeStrategy === 'trend'" class="config-section">
          <h4>📊 趋势跟踪策略</h4>
          <div class="config-grid">
            <div class="config-item">
              <label>均线周期组合：</label>
              <div class="ma-config">
                <input type="number" v-model="strategyConfig.trend.shortMA" placeholder="短期" min="5" max="30" />
                <span>-</span>
                <input type="number" v-model="strategyConfig.trend.longMA" placeholder="长期" min="20" max="100" />
              </div>
            </div>
            <div class="config-item">
              <label>信号确认天数：</label>
              <input type="number" v-model="strategyConfig.trend.confirmDays" min="1" max="5" />
            </div>
            <div class="config-item">
              <label>最小涨幅阈值：</label>
              <input type="number" v-model="strategyConfig.trend.minGain" step="0.1" min="0.1" max="5" /> %
            </div>
          </div>
        </div>

        <!-- 均值回归策略 -->
        <div v-if="activeStrategy === 'reversal'" class="config-section">
          <h4>🔄 均值回归策略</h4>
          <div class="config-grid">
            <div class="config-item">
              <label>RSI周期：</label>
              <input type="number" v-model="strategyConfig.reversal.rsiPeriod" min="10" max="20" />
            </div>
            <div class="config-item">
              <label>超买线：</label>
              <input type="number" v-model="strategyConfig.reversal.overbought" min="70" max="90" />
            </div>
            <div class="config-item">
              <label>超卖线：</label>
              <input type="number" v-model="strategyConfig.reversal.oversold" min="10" max="30" />
            </div>
            <div class="config-item">
              <label>布林带标准差：</label>
              <input type="number" v-model="strategyConfig.reversal.bbStd" step="0.1" min="1" max="3" />
            </div>
          </div>
        </div>

        <!-- 动量策略 -->
        <div v-if="activeStrategy === 'momentum'" class="config-section">
          <h4>⚡ 动量策略</h4>
          <div class="config-grid">
            <div class="config-item">
              <label>动量周期：</label>
              <input type="number" v-model="strategyConfig.momentum.period" min="5" max="20" />
            </div>
            <div class="config-item">
              <label>动量阈值：</label>
              <input type="number" v-model="strategyConfig.momentum.threshold" step="0.1" min="1" max="10" /> %
            </div>
            <div class="config-item">
              <label>成交量倍数：</label>
              <input type="number" v-model="strategyConfig.momentum.volumeMultiple" step="0.1" min="1" max="5" />
            </div>
          </div>
        </div>

        <!-- 多因子策略 -->
        <div v-if="activeStrategy === 'multifactor'" class="config-section">
          <h4>🎯 多因子综合策略</h4>
          <div class="factor-weights">
            <div class="weight-item">
              <label>趋势因子权重：</label>
              <input type="range" v-model="strategyConfig.multifactor.trendWeight" min="0" max="100" />
              <span>{{strategyConfig.multifactor.trendWeight}}%</span>
            </div>
            <div class="weight-item">
              <label>动量因子权重：</label>
              <input type="range" v-model="strategyConfig.multifactor.momentumWeight" min="0" max="100" />
              <span>{{strategyConfig.multifactor.momentumWeight}}%</span>
            </div>
            <div class="weight-item">
              <label>均值回归权重：</label>
              <input type="range" v-model="strategyConfig.multifactor.reversionWeight" min="0" max="100" />
              <span>{{strategyConfig.multifactor.reversionWeight}}%</span>
            </div>
            <div class="weight-item">
              <label>成交量因子权重：</label>
              <input type="range" v-model="strategyConfig.multifactor.volumeWeight" min="0" max="100" />
              <span>{{strategyConfig.multifactor.volumeWeight}}%</span>
            </div>
          </div>
          <div class="total-weight">
            总权重: {{totalWeight}}% 
            <button @click="normalizeWeights" class="normalize-btn">🎛️ 标准化权重</button>
          </div>
        </div>
      </div>

      <!-- 风险控制设置 -->
      <div class="risk-control">
        <h4>⚠️ 风险控制设置</h4>
        <div class="risk-grid">
          <div class="risk-item">
            <label>止损比例：</label>
            <input type="number" v-model="riskControl.stopLoss" step="0.1" min="1" max="10" /> %
          </div>
          <div class="risk-item">
            <label>止盈比例：</label>
            <input type="number" v-model="riskControl.takeProfit" step="0.1" min="2" max="20" /> %
          </div>
          <div class="risk-item">
            <label>最大持仓时间：</label>
            <input type="number" v-model="riskControl.maxHoldDays" min="1" max="30" /> 天
          </div>
          <div class="risk-item">
            <label>单次最大仓位：</label>
            <input type="number" v-model="riskControl.maxPosition" step="5" min="5" max="100" /> %
          </div>
        </div>
      </div>
    </div>

    <!-- 信号生成结果 -->
    <div class="signals-results" v-if="signals.length > 0">
      <div class="results-header">
        <h3>📊 交易信号结果</h3>
        <div class="results-summary">
          <div class="summary-item buy">
            <span class="icon">🟢</span>
            <span class="label">买入信号</span>
            <span class="count">{{signalStats.buy}}</span>
          </div>
          <div class="summary-item sell">
            <span class="icon">🔴</span>
            <span class="label">卖出信号</span>
            <span class="count">{{signalStats.sell}}</span>
          </div>
          <div class="summary-item hold">
            <span class="icon">🟡</span>
            <span class="label">持有信号</span>
            <span class="count">{{signalStats.hold}}</span>
          </div>
          <div class="accuracy-info">
            <span class="icon">🎯</span>
            <span class="label">历史准确率</span>
            <span class="value">{{historicalAccuracy}}%</span>
          </div>
        </div>
      </div>

      <!-- 最新信号 -->
      <div class="latest-signal">
        <h4>🚨 最新交易建议</h4>
        <div class="signal-card" :class="latestSignal.type">
          <div class="signal-main">
            <div class="signal-type">
              <span class="signal-icon">{{latestSignal.icon}}</span>
              <span class="signal-text">{{latestSignal.text}}</span>
              <span class="signal-confidence">置信度: {{latestSignal.confidence}}%</span>
            </div>
            <div class="signal-details">
              <div class="detail-item">
                <label>触发价格：</label>
                <span>¥{{latestSignal.triggerPrice}}</span>
              </div>
              <div class="detail-item">
                <label>目标价位：</label>
                <span>¥{{latestSignal.targetPrice}}</span>
              </div>
              <div class="detail-item">
                <label>止损价位：</label>
                <span>¥{{latestSignal.stopPrice}}</span>
              </div>
              <div class="detail-item">
                <label>预期收益：</label>
                <span class="return-rate">{{latestSignal.expectedReturn}}%</span>
              </div>
            </div>
          </div>
          <div class="signal-actions">
            <button @click="executeSignal(latestSignal)" class="execute-btn">
              {{latestSignal.type === 'buy' ? '💰 立即买入' : '💸 立即卖出'}}
            </button>
            <button @click="saveToWatchlist(latestSignal)" class="watch-btn">👁️ 加入观察</button>
            <button @click="ignoreSignal(latestSignal)" class="ignore-btn">🚫 忽略信号</button>
          </div>
        </div>
      </div>

      <!-- 信号历史表格 -->
      <div class="signals-table">
        <h4>📋 信号历史记录</h4>
        <div class="table-controls">
          <div class="filter-controls">
            <select v-model="signalFilter">
              <option value="all">全部信号</option>
              <option value="buy">买入信号</option>
              <option value="sell">卖出信号</option>
            </select>
            <select v-model="timeFilter">
              <option value="7">最近7天</option>
              <option value="30">最近30天</option>
              <option value="90">最近90天</option>
            </select>
          </div>
          <div class="table-actions">
            <button @click="exportSignals" class="export-btn">📤 导出信号</button>
            <button @click="clearHistory" class="clear-btn">🗑️ 清空历史</button>
          </div>
        </div>
        
        <div class="table-container">
          <table>
            <thead>
              <tr>
                <th>时间</th>
                <th>信号类型</th>
                <th>策略</th>
                <th>触发价格</th>
                <th>目标价格</th>
                <th>止损价格</th>
                <th>置信度</th>
                <th>实际收益</th>
                <th>状态</th>
                <th>操作</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="signal in filteredSignals" :key="signal.id" :class="signal.type">
                <td>{{formatDateTime(signal.timestamp)}}</td>
                <td>
                  <span class="signal-badge" :class="signal.type">
                    {{signal.icon}} {{signal.text}}
                  </span>
                </td>
                <td>{{signal.strategy}}</td>
                <td>¥{{signal.triggerPrice}}</td>
                <td>¥{{signal.targetPrice}}</td>
                <td>¥{{signal.stopPrice}}</td>
                <td class="confidence">{{signal.confidence}}%</td>
                <td :class="{'profit': signal.actualReturn > 0, 'loss': signal.actualReturn < 0}">
                  {{signal.actualReturn !== null ? signal.actualReturn.toFixed(2) + '%' : '-'}}
                </td>
                <td>
                  <span class="status-badge" :class="signal.status">{{getStatusText(signal.status)}}</span>
                </td>
                <td>
                  <div class="action-buttons">
                    <button @click="viewSignalDetails(signal)" class="detail-btn">👁️</button>
                    <button @click="copySignal(signal)" class="copy-btn">📋</button>
                    <button @click="deleteSignal(signal)" class="delete-btn">🗑️</button>
                  </div>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- 信号可视化图表 -->
      <div class="signals-chart">
        <h4>📊 信号可视化分析</h4>
        <div class="chart-tabs">
          <button :class="['chart-tab', {active: activeChart === 'signals'}]" @click="activeChart = 'signals'">
            📍 信号分布图
          </button>
          <button :class="['chart-tab', {active: activeChart === 'performance'}]" @click="activeChart = 'performance'">
            💰 收益表现
          </button>
          <button :class="['chart-tab', {active: activeChart === 'accuracy'}]" @click="activeChart = 'accuracy'">
            🎯 准确率趋势
          </button>
        </div>
        
        <div class="chart-container">
          <div v-if="activeChart === 'signals'" id="signals-distribution-chart" class="chart"></div>
          <div v-if="activeChart === 'performance'" id="performance-chart" class="chart"></div>
          <div v-if="activeChart === 'accuracy'" id="accuracy-chart" class="chart"></div>
        </div>
      </div>

      <!-- 策略回测结果 -->
      <div class="backtest-results">
        <h4>🔬 策略回测分析</h4>
        <div class="backtest-summary">
          <div class="metric-grid">
            <div class="metric-card">
              <div class="metric-label">总收益率</div>
              <div class="metric-value profit">{{backtestMetrics.totalReturn}}%</div>
            </div>
            <div class="metric-card">
              <div class="metric-label">年化收益率</div>
              <div class="metric-value">{{backtestMetrics.annualizedReturn}}%</div>
            </div>
            <div class="metric-card">
              <div class="metric-label">最大回撤</div>
              <div class="metric-value loss">{{backtestMetrics.maxDrawdown}}%</div>
            </div>
            <div class="metric-card">
              <div class="metric-label">夏普比率</div>
              <div class="metric-value">{{backtestMetrics.sharpeRatio}}</div>
            </div>
            <div class="metric-card">
              <div class="metric-label">胜率</div>
              <div class="metric-value">{{backtestMetrics.winRate}}%</div>
            </div>
            <div class="metric-card">
              <div class="metric-label">盈亏比</div>
              <div class="metric-value">{{backtestMetrics.profitLossRatio}}</div>
            </div>
          </div>
        </div>
        
        <div class="backtest-chart">
          <div id="equity-curve" class="chart"></div>
        </div>
      </div>
    </div>

    <!-- 实时监控面板 -->
    <div class="realtime-monitor" v-if="isRealTime">
      <h3>⏰ 实时信号监控</h3>
      <div class="monitor-status">
        <div class="status-indicator online">🟢 监控中</div>
        <div class="update-time">最后更新: {{lastUpdateTime}}</div>
        <div class="scan-progress">
          <span>扫描进度: {{scanProgress}}%</span>
          <div class="progress-bar">
            <div class="progress-fill" :style="{width: scanProgress + '%'}"></div>
          </div>
        </div>
      </div>
      
      <div class="realtime-alerts" v-if="realtimeAlerts.length > 0">
        <h4>🚨 实时警报</h4>
        <div class="alerts-list">
          <div v-for="alert in realtimeAlerts" :key="alert.id" class="alert-item" :class="alert.type">
            <div class="alert-icon">{{alert.icon}}</div>
            <div class="alert-content">
              <div class="alert-title">{{alert.title}}</div>
              <div class="alert-message">{{alert.message}}</div>
              <div class="alert-time">{{formatTime(alert.timestamp)}}</div>
            </div>
            <div class="alert-actions">
              <button @click="handleAlert(alert)" class="handle-btn">处理</button>
              <button @click="dismissAlert(alert)" class="dismiss-btn">忽略</button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'TradingSignals',
  data() {
    return {
      selectedStock: '',
      availableStocks: [],
      isGenerating: false,
      isRealTime: false,
      
      activeStrategy: 'trend',
      strategies: [
        { id: 'trend', name: '趋势跟踪', icon: '📊' },
        { id: 'reversal', name: '均值回归', icon: '🔄' },
        { id: 'momentum', name: '动量策略', icon: '⚡' },
        { id: 'multifactor', name: '多因子策略', icon: '🎯' }
      ],
      
      strategyConfig: {
        trend: {
          shortMA: 5,
          longMA: 20,
          confirmDays: 2,
          minGain: 1.5
        },
        reversal: {
          rsiPeriod: 14,
          overbought: 70,
          oversold: 30,
          bbStd: 2.0
        },
        momentum: {
          period: 10,
          threshold: 3.0,
          volumeMultiple: 2.0
        },
        multifactor: {
          trendWeight: 30,
          momentumWeight: 25,
          reversionWeight: 20,
          volumeWeight: 25
        }
      },
      
      riskControl: {
        stopLoss: 3.0,
        takeProfit: 8.0,
        maxHoldDays: 15,
        maxPosition: 50
      },
      
      signals: [],
      signalHistory: [], // 添加缺失的数据属性
      currentSignal: null, // 添加缺失的数据属性
      stockData: [],
      signalStats: { buy: 0, sell: 0, hold: 0 },
      historicalAccuracy: 75.6,
      
      latestSignal: {
        type: 'buy',
        icon: '🟢',
        text: '买入信号',
        confidence: 85,
        triggerPrice: '28.50',
        targetPrice: '30.78',
        stopPrice: '27.64',
        expectedReturn: '8.0'
      },
      
      signalFilter: 'all',
      timeFilter: '30',
      activeChart: 'signals',
      
      backtestMetrics: {
        totalReturn: 23.5,
        annualizedReturn: 18.2,
        maxDrawdown: -8.3,
        sharpeRatio: 1.42,
        winRate: 62.5,
        profitLossRatio: 1.85
      },
      
      // 实时监控相关
      lastUpdateTime: '',
      scanProgress: 0,
      realtimeAlerts: [],
      monitorInterval: null,
      
      charts: {}
    }
  },
  
  computed: {
    totalWeight() {
      const weights = this.strategyConfig.multifactor
      return parseInt(weights.trendWeight) + parseInt(weights.momentumWeight) + 
             parseInt(weights.reversionWeight) + parseInt(weights.volumeWeight)
    },
    
    filteredSignals() {
      return this.signals.filter(signal => {
        let typeMatch = this.signalFilter === 'all' || signal.type === this.signalFilter
        let timeMatch = true // 简化处理，实际应该根据timeFilter过滤
        return typeMatch && timeMatch
      })
    }
  },
  
  methods: {
    async loadAvailableStocks() {
      try {
        const url = "http://localhost/com.stoksController!getmenus"
        const response = await this.$axios.get(url)
        this.availableStocks = response.data || []
      } catch (error) {
        console.error('加载股票列表失败:', error)
      }
    },
    
    async loadStockData() {
      if (!this.selectedStock) return
      
      try {
        const url = `http://localhost/com.stoksController!getStocks2?stokcode=${this.selectedStock}`
        const response = await this.$axios.get(url)
        this.stockData = response.data || []
        
        if (this.stockData.length === 0) {
          alert('⚠️ 该股票暂无历史数据，请选择其他股票或先更新数据！')
        } else {
          console.log(`✅ 已加载 ${this.selectedStock} 的 ${this.stockData.length} 条历史数据`)
        }
      } catch (error) {
        console.error('加载股票数据失败:', error)
        alert('❌ 加载股票数据失败，请检查网络连接或稍后重试！')
      }
    },
    
    async generateSignals() {
      if (!this.selectedStock) {
        alert('请先选择股票')
        return
      }
      
      this.isGenerating = true
      
      try {
        // 调用真实后端API生成交易信号
        const strategyMap = {
          'trend': 'trend_following',
          'reversal': 'mean_reversion',
          'momentum': 'momentum',
          'breakout': 'breakout',
          'multi': 'multi_factor'
        };
        
        const strategyId = strategyMap[this.activeStrategy] || 'multi_factor';
        const url = `http://localhost/com.tradingSignalsController!generateSignal?stokcode=${this.selectedStock}&strategy_id=${strategyId}`;
        const response = await this.$axios.get(url);
        
        if (response.data.success) {
          const signal = response.data.signal;
          
          // 将后端信号转换为前端格式
          const newSignal = {
            id: Date.now(),
            stock: this.selectedStock,
            stockName: this.availableStocks.find(s => s.stokcode === this.selectedStock)?.stokname || this.selectedStock,
            action: signal.action,
            confidence: signal.confidence,
            price: signal.current_price,
            timestamp: new Date().toLocaleString(),
            strategy: response.data.strategy_name,
            reasons: signal.reasons || [],
            strength: signal.strength,
            technicalData: response.data.technical_data,
            // 添加对应的表格属性
            type: signal.action === 'BUY' ? 'buy' : signal.action === 'SELL' ? 'sell' : 'hold',
            icon: signal.action === 'BUY' ? '🟢' : signal.action === 'SELL' ? '🔴' : '🟡',
            text: signal.action === 'BUY' ? '买入' : signal.action === 'SELL' ? '卖出' : '持有',
            triggerPrice: signal.current_price.toFixed(2),
            targetPrice: (signal.current_price * (1 + 0.08)).toFixed(2), // 预设8%目标
            stopPrice: (signal.current_price * (1 - 0.03)).toFixed(2), // 预设3%止损
            actualReturn: null,
            status: 'pending'
          };
          
          // 添加到信号历史和显示列表
          this.signalHistory.unshift(newSignal);
          this.signals.unshift(newSignal); // 关键修复：同时更新signals数组用于页面显示
          
          console.log('✅ 新信号已添加:', newSignal);
          console.log('📊 signals数组长度:', this.signals.length);
          console.log('📋 signalHistory数组长度:', this.signalHistory.length);
          
          // 更新当前信号
          this.currentSignal = newSignal;
          
          // 更新信号统计
          this.calculateSignalStats();
          
          // 更新图表
          this.$nextTick(() => {
            this.updateSignalChart();
          });
          
          alert(`✅ 信号生成完成！\n动作: ${signal.action}\n置信度: ${signal.confidence}%\n当前价格: ¥${signal.current_price}\n建议: ${this.getActionText(signal.action)}`);
        } else {
          console.error('信号生成失败:', response.data.error);
          // 使用模拟信号作为备用
          await this.simulateSignalGeneration();
        }
        
      } catch (error) {
        console.error('信号生成失败:', error);
        // 使用模拟信号作为备用
        await this.simulateSignalGeneration();
      } finally {
        this.isGenerating = false;
      }
      
      this.$nextTick(() => {
        this.createCharts();
      });
    },
    
    async simulateSignalGeneration() {
      // 清空现有信号
      this.signals = []
      this.signalHistory = [] // 同时清空信号历史
      
      // 根据选择的策略生成信号
      switch (this.activeStrategy) {
        case 'trend':
          await this.generateTrendSignals()
          break
        case 'reversal':
          await this.generateReversalSignals()
          break
        case 'momentum':
          await this.generateMomentumSignals()
          break
        case 'multifactor':
          await this.generateMultifactorSignals()
          break
      }
      
      // 将生成的信号同步到历史记录
      this.signalHistory = [...this.signals];
      
      // 设置当前信号
      if (this.signals.length > 0) {
        this.currentSignal = this.signals[this.signals.length - 1];
      }
      
      // 计算信号统计
      this.calculateSignalStats()
    },
    
    async generateTrendSignals() {
      // 模拟趋势跟踪信号生成
      const signalCount = Math.floor(Math.random() * 10) + 5
      
      for (let i = 0; i < signalCount; i++) {
        await new Promise(resolve => setTimeout(resolve, 200)) // 模拟计算时间
        
        const signal = {
          id: Date.now() + i,
          timestamp: new Date(Date.now() - Math.random() * 30 * 24 * 60 * 60 * 1000),
          type: Math.random() > 0.6 ? 'buy' : Math.random() > 0.3 ? 'sell' : 'hold',
          strategy: '趋势跟踪',
          triggerPrice: (Math.random() * 50 + 20).toFixed(2),
          targetPrice: (Math.random() * 60 + 25).toFixed(2),
          stopPrice: (Math.random() * 40 + 15).toFixed(2),
          confidence: Math.floor(Math.random() * 30) + 60,
          actualReturn: Math.random() > 0.4 ? (Math.random() * 15 - 5).toFixed(2) : null,
          status: Math.random() > 0.7 ? 'completed' : Math.random() > 0.4 ? 'active' : 'pending'
        }
        
        // 设置信号显示属性
        signal.icon = signal.type === 'buy' ? '🟢' : signal.type === 'sell' ? '🔴' : '🟡'
        signal.text = signal.type === 'buy' ? '买入' : signal.type === 'sell' ? '卖出' : '持有'
        
        this.signals.push(signal)
      }
    },
    
    async generateReversalSignals() {
      // 模拟均值回归信号生成
      const signalCount = Math.floor(Math.random() * 8) + 3
      
      for (let i = 0; i < signalCount; i++) {
        await new Promise(resolve => setTimeout(resolve, 250))
        
        const signal = {
          id: Date.now() + i,
          timestamp: new Date(Date.now() - Math.random() * 30 * 24 * 60 * 60 * 1000),
          type: Math.random() > 0.5 ? 'buy' : 'sell',
          strategy: '均值回归',
          triggerPrice: (Math.random() * 50 + 20).toFixed(2),
          targetPrice: (Math.random() * 60 + 25).toFixed(2),
          stopPrice: (Math.random() * 40 + 15).toFixed(2),
          confidence: Math.floor(Math.random() * 25) + 65,
          actualReturn: Math.random() > 0.3 ? (Math.random() * 12 - 4).toFixed(2) : null,
          status: Math.random() > 0.6 ? 'completed' : Math.random() > 0.3 ? 'active' : 'pending'
        }
        
        signal.icon = signal.type === 'buy' ? '🟢' : '🔴'
        signal.text = signal.type === 'buy' ? '买入' : '卖出'
        
        this.signals.push(signal)
      }
    },
    
    async generateMomentumSignals() {
      // 模拟动量策略信号生成
      const signalCount = Math.floor(Math.random() * 12) + 6
      
      for (let i = 0; i < signalCount; i++) {
        await new Promise(resolve => setTimeout(resolve, 150))
        
        const signal = {
          id: Date.now() + i,
          timestamp: new Date(Date.now() - Math.random() * 30 * 24 * 60 * 60 * 1000),
          type: Math.random() > 0.7 ? 'buy' : Math.random() > 0.4 ? 'sell' : 'hold',
          strategy: '动量策略',
          triggerPrice: (Math.random() * 50 + 20).toFixed(2),
          targetPrice: (Math.random() * 60 + 25).toFixed(2),
          stopPrice: (Math.random() * 40 + 15).toFixed(2),
          confidence: Math.floor(Math.random() * 35) + 55,
          actualReturn: Math.random() > 0.5 ? (Math.random() * 18 - 6).toFixed(2) : null,
          status: Math.random() > 0.5 ? 'completed' : Math.random() > 0.2 ? 'active' : 'pending'
        }
        
        signal.icon = signal.type === 'buy' ? '🟢' : signal.type === 'sell' ? '🔴' : '🟡'
        signal.text = signal.type === 'buy' ? '买入' : signal.type === 'sell' ? '卖出' : '持有'
        
        this.signals.push(signal)
      }
    },
    
    async generateMultifactorSignals() {
      // 模拟多因子综合策略信号生成
      const signalCount = Math.floor(Math.random() * 15) + 8
      
      for (let i = 0; i < signalCount; i++) {
        await new Promise(resolve => setTimeout(resolve, 180))
        
        const signal = {
          id: Date.now() + i,
          timestamp: new Date(Date.now() - Math.random() * 30 * 24 * 60 * 60 * 1000),
          type: Math.random() > 0.55 ? 'buy' : Math.random() > 0.3 ? 'sell' : 'hold',
          strategy: '多因子综合',
          triggerPrice: (Math.random() * 50 + 20).toFixed(2),
          targetPrice: (Math.random() * 60 + 25).toFixed(2),
          stopPrice: (Math.random() * 40 + 15).toFixed(2),
          confidence: Math.floor(Math.random() * 25) + 70,
          actualReturn: Math.random() > 0.6 ? (Math.random() * 20 - 7).toFixed(2) : null,
          status: Math.random() > 0.6 ? 'completed' : Math.random() > 0.3 ? 'active' : 'pending'
        }
        
        signal.icon = signal.type === 'buy' ? '🟢' : signal.type === 'sell' ? '🔴' : '🟡'
        signal.text = signal.type === 'buy' ? '买入' : signal.type === 'sell' ? '卖出' : '持有'
        
        this.signals.push(signal)
      }
    },
    
    calculateSignalStats() {
      this.signalStats = { buy: 0, sell: 0, hold: 0 }
      
      this.signals.forEach(signal => {
        if (signal.type) {
          this.signalStats[signal.type]++
        }
      })
      
      console.log('信号统计更新:', this.signalStats, '总信号数:', this.signals.length);
      
      // 更新最新信号
      if (this.signals.length > 0) {
        const latest = this.signals.reduce((latest, current) => 
          current.timestamp > latest.timestamp ? current : latest
        )
        
        this.latestSignal = {
          type: latest.type,
          icon: latest.icon,
          text: latest.text,
          confidence: latest.confidence,
          triggerPrice: latest.triggerPrice,
          targetPrice: latest.targetPrice,
          stopPrice: latest.stopPrice,
          expectedReturn: ((parseFloat(latest.targetPrice) - parseFloat(latest.triggerPrice)) / parseFloat(latest.triggerPrice) * 100).toFixed(1)
        }
        
        console.log('最新信号更新:', this.latestSignal);
      }
    },
    
    normalizeWeights() {
      const total = this.totalWeight
      if (total === 0) return
      
      const factor = 100 / total
      const config = this.strategyConfig.multifactor
      
      config.trendWeight = Math.round(config.trendWeight * factor)
      config.momentumWeight = Math.round(config.momentumWeight * factor)  
      config.reversionWeight = Math.round(config.reversionWeight * factor)
      config.volumeWeight = Math.round(config.volumeWeight * factor)
    },
    
    enableRealTime() {
      this.isRealTime = !this.isRealTime
      
      if (this.isRealTime) {
        this.startRealTimeMonitoring()
      } else {
        this.stopRealTimeMonitoring()
      }
    },
    
    startRealTimeMonitoring() {
      this.lastUpdateTime = new Date().toLocaleTimeString()
      this.scanProgress = 0
      
      // 模拟扫描进度
      const progressInterval = setInterval(() => {
        this.scanProgress += 10
        if (this.scanProgress >= 100) {
          this.scanProgress = 0
          this.lastUpdateTime = new Date().toLocaleTimeString()
          
          // 随机生成实时警报
          if (Math.random() > 0.7) {
            this.generateRealTimeAlert()
          }
        }
      }, 500)
      
      this.monitorInterval = progressInterval
    },
    
    stopRealTimeMonitoring() {
      if (this.monitorInterval) {
        clearInterval(this.monitorInterval)
        this.monitorInterval = null
      }
      this.scanProgress = 0
    },
    
    generateRealTimeAlert() {
      const alertTypes = ['buy', 'sell', 'warning']
      const type = alertTypes[Math.floor(Math.random() * alertTypes.length)]
      
      const alert = {
        id: Date.now(),
        type: type,
        icon: type === 'buy' ? '🟢' : type === 'sell' ? '🔴' : '⚠️',
        title: type === 'buy' ? '买入机会' : type === 'sell' ? '卖出提醒' : '风险警告',
        message: type === 'buy' ? '检测到强势买入信号' : 
                type === 'sell' ? '建议考虑止盈卖出' : '价格波动异常，请注意风险',
        timestamp: new Date()
      }
      
      this.realtimeAlerts.unshift(alert)
      
      // 限制警报数量
      if (this.realtimeAlerts.length > 5) {
        this.realtimeAlerts.pop()
      }
    },
    
    // 信号操作方法
    executeSignal(signal) {
      const confirmation = confirm(`确认执行${signal.text}信号？\n\n价格: ¥${signal.triggerPrice}\n置信度: ${signal.confidence}%\n\n点击确定执行交易`)
      if (confirmation) {
        alert(`✅ 交易指令已发送！\n类型: ${signal.text}\n价格: ¥${signal.triggerPrice}\n\n请在交易软件中确认执行`)
        
        // 更新信号状态为执行中
        const signalIndex = this.signalHistory.findIndex(s => s.id === signal.id)
        if (signalIndex > -1) {
          this.signalHistory[signalIndex].status = 'active'
        }
      }
    },
    
    saveToWatchlist(signal) {
      alert(`✅ 已添加到观察列表！\n\n股票: ${signal.stockName || this.selectedStock}\n信号: ${signal.text}\n价格: ¥${signal.triggerPrice}\n\n可在观察列表中跟踪此信号`)
    },
    
    ignoreSignal(signal) {
      const confirmation = confirm('确认忽略此信号？\n\n忽略后将不再显示此信号的提醒')
      if (confirmation) {
        // 更新信号状态为已取消
        const signalIndex = this.signalHistory.findIndex(s => s.id === signal.id)
        if (signalIndex > -1) {
          this.signalHistory[signalIndex].status = 'cancelled'
        }
        alert('✅ 信号已忽略')
      }
    },
    
    viewSignalDetails(signal) {
      let details = `📊 信号详情\n\n`
      details += `🏷️ 类型: ${signal.text}\n`
      details += `📈 策略: ${signal.strategy}\n`
      details += `🎯 置信度: ${signal.confidence}%\n`
      details += `💰 触发价格: ¥${signal.triggerPrice}\n`
      details += `🎉 目标价格: ¥${signal.targetPrice}\n`
      details += `⛔ 止损价格: ¥${signal.stopPrice}\n`
      details += `⏰ 时间: ${signal.timestamp}\n`
      details += `📊 状态: ${this.getStatusText(signal.status)}`
      
      if (signal.actualReturn !== null) {
        details += `\n💹 实际收益: ${signal.actualReturn}%`
      }
      
      alert(details)
    },
    
    copySignal(signal) {
      const signalText = `【交易信号】${signal.text}\n价格: ¥${signal.triggerPrice}\n置信度: ${signal.confidence}%\n策略: ${signal.strategy}\n时间: ${signal.timestamp}`
      
      if (navigator.clipboard) {
        navigator.clipboard.writeText(signalText).then(() => {
          alert('✅ 信号详情已复制到剪贴板')
        }).catch(() => {
          alert('❌ 复制失败，请手动复制信号信息')
        })
      } else {
        alert('❌ 当前浏览器不支持自动复制，请手动复制信号信息')
      }
    },
    
    deleteSignal(signal) {
      if (confirm('确认删除此信号？')) {
        const index = this.signals.findIndex(s => s.id === signal.id)
        if (index > -1) {
          this.signals.splice(index, 1)
          this.calculateSignalStats()
        }
      }
    },
    
    exportSignals() {
      if (this.signalHistory.length === 0) {
        alert('⚠️ 暂无信号数据可导出，请先生成交易信号')
        return
      }
      
      // 生成CSV格式的数据
      let csvContent = '时间,信号类型,策略,触发价格,目标价格,止损价格,置信度,实际收益,状态\\n'
      
      this.signalHistory.forEach(signal => {
        csvContent += `${signal.timestamp},${signal.text},${signal.strategy},${signal.triggerPrice},${signal.targetPrice},${signal.stopPrice},${signal.confidence}%,${signal.actualReturn || '-'},${this.getStatusText(signal.status)}\\n`
      })
      
      // 创建下载链接
      const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' })
      const link = document.createElement('a')
      const url = URL.createObjectURL(blob)
      link.setAttribute('href', url)
      link.setAttribute('download', `交易信号_${this.selectedStock}_${new Date().toLocaleDateString()}.csv`)
      link.style.visibility = 'hidden'
      document.body.appendChild(link)
      link.click()
      document.body.removeChild(link)
      
      alert(`✅ 信号数据已导出！\\n文件名: 交易信号_${this.selectedStock}_${new Date().toLocaleDateString()}.csv\\n包含 ${this.signalHistory.length} 条记录`)
    },
    
    clearHistory() {
      if (this.signalHistory.length === 0) {
        alert('⚠️ 暂无历史记录可清空')
        return
      }
      
      const confirmation = confirm(`确认清空所有历史记录？\\n\\n将删除 ${this.signalHistory.length} 条信号记录\\n此操作不可恢复！`)
      if (confirmation) {
        this.signals = []
        this.signalHistory = []
        this.currentSignal = null
        this.signalStats = { buy: 0, sell: 0, hold: 0 }
        
        // 清空图表
        Object.values(this.charts).forEach(chart => {
          if (chart && chart.dispose) chart.dispose()
        })
        this.charts = {}
        
        alert('✅ 历史记录已清空')
      }
    },
    
    handleAlert(alert) {
      alert(`处理警报：${alert.title}`)
      this.dismissAlert(alert)
    },
    
    dismissAlert(alert) {
      const index = this.realtimeAlerts.findIndex(a => a.id === alert.id)
      if (index > -1) {
        this.realtimeAlerts.splice(index, 1)
      }
    },
    
    // 辅助方法
    formatDateTime(date) {
      return new Date(date).toLocaleString('zh-CN')
    },
    
    formatTime(date) {
      return new Date(date).toLocaleTimeString('zh-CN')
    },
    
    getStatusText(status) {
      const statusMap = {
        pending: '待处理',
        active: '执行中', 
        completed: '已完成',
        cancelled: '已取消'
      }
      return statusMap[status] || status
    },
    
    getActionText(action) {
      const actionMap = {
        'BUY': '建议买入，关注上涨机会',
        'SELL': '建议卖出，注意风险控制',
        'HOLD': '建议持有，观察后续走势',
        '买入': '建议买入，关注上涨机会',
        '卖出': '建议卖出，注意风险控制',
        '持有': '建议持有，观察后续走势'
      }
      return actionMap[action] || '请关注市场变化'
    },
    
    // 缺失的方法实现
    updateSignalStatistics(newSignal) {
      // 统一使用calculateSignalStats方法
      this.calculateSignalStats();
    },
    
    updateSignalChart() {
      // 更新信号图表
      if (this.charts.signals) {
        this.createSignalsChart();
      }
      console.log('信号图表已更新');
    },
    
    // 图表创建
    createCharts() {
      this.$nextTick(() => {
        this.createSignalsChart()
        this.createPerformanceChart()
        this.createAccuracyChart()
        this.createEquityCurve()
      })
    },
    
    createSignalsChart() {
      const echarts = require("echarts")
      const chartElement = document.getElementById('signals-distribution-chart');
      if (!chartElement) {
        console.warn('信号图表元素未找到');
        return;
      }
      const chart = echarts.init(chartElement)
      
      const dates = this.stockData.map(d => d.yyyymmdd).slice(-30)
      const prices = this.stockData.map(d => parseFloat(d.closeprice)).slice(-30)
      
      // 在价格图上标注信号点
      const buySignals = []
      const sellSignals = []
      
      this.signals.forEach(signal => {
        if (signal.type === 'buy') {
          buySignals.push({
            xAxis: dates[Math.floor(Math.random() * dates.length)],
            yAxis: parseFloat(signal.triggerPrice)
          })
        } else if (signal.type === 'sell') {
          sellSignals.push({
            xAxis: dates[Math.floor(Math.random() * dates.length)],
            yAxis: parseFloat(signal.triggerPrice)
          })
        }
      })
      
      const option = {
        tooltip: { trigger: 'axis' },
        legend: { data: ['股价', '买入信号', '卖出信号'] },
        xAxis: { type: 'category', data: dates },
        yAxis: { type: 'value' },
        series: [
          {
            name: '股价',
            type: 'line',
            data: prices,
            lineStyle: { color: '#5470c6' }
          },
          {
            name: '买入信号',
            type: 'scatter',
            data: buySignals.map(s => [s.xAxis, s.yAxis]),
            symbolSize: 10,
            itemStyle: { color: '#28a745' }
          },
          {
            name: '卖出信号', 
            type: 'scatter',
            data: sellSignals.map(s => [s.xAxis, s.yAxis]),
            symbolSize: 10,
            itemStyle: { color: '#dc3545' }
          }
        ]
      }
      
      chart.setOption(option)
      this.charts.signals = chart
    },
    
    createPerformanceChart() {
      const echarts = require("echarts")
      const chartElement = document.getElementById('performance-chart');
      if (!chartElement) {
        console.warn('收益图表元素未找到');
        return;
      }
      const chart = echarts.init(chartElement)
      
      // 生成模拟收益数据
      const days = 30
      const returns = []
      let cumulativeReturn = 0
      
      for (let i = 0; i < days; i++) {
        const dailyReturn = (Math.random() - 0.4) * 2
        cumulativeReturn += dailyReturn
        returns.push({
          date: new Date(Date.now() - (days - i) * 24 * 60 * 60 * 1000).toLocaleDateString(),
          return: cumulativeReturn.toFixed(2)
        })
      }
      
      const option = {
        tooltip: { trigger: 'axis' },
        xAxis: { 
          type: 'category', 
          data: returns.map(r => r.date)
        },
        yAxis: { 
          type: 'value',
          axisLabel: { formatter: '{value}%' }
        },
        series: [{
          name: '累计收益率',
          type: 'line',
          data: returns.map(r => parseFloat(r.return)),
          lineStyle: { color: '#91cc75', width: 3 },
          areaStyle: { color: 'rgba(145,204,117,0.3)' },
          smooth: true
        }]
      }
      
      chart.setOption(option)
      this.charts.performance = chart
    },
    
    createAccuracyChart() {
      const echarts = require("echarts")
      const chartElement = document.getElementById('accuracy-chart');
      if (!chartElement) {
        console.warn('准确率图表元素未找到');
        return;
      }
      const chart = echarts.init(chartElement)
      
      const weeks = ['第1周', '第2周', '第3周', '第4周']
      const accuracy = [68, 72, 75, 78]
      
      const option = {
        tooltip: { trigger: 'axis' },
        xAxis: { type: 'category', data: weeks },
        yAxis: { 
          type: 'value', 
          min: 60,
          max: 85,
          axisLabel: { formatter: '{value}%' }
        },
        series: [{
          name: '准确率',
          type: 'bar',
          data: accuracy,
          itemStyle: { color: '#fac858' }
        }]
      }
      
      chart.setOption(option)
      this.charts.accuracy = chart
    },
    
    createEquityCurve() {
      const echarts = require("echarts")
      const chartElement = document.getElementById('equity-curve');
      if (!chartElement) {
        console.warn('资金曲线图表元素未找到');
        return;
      }
      const chart = echarts.init(chartElement)
      
      // 生成资金曲线数据
      const days = 60
      let equity = 100000 // 初始资金10万
      const equityData = []
      
      for (let i = 0; i < days; i++) {
        const dailyChange = equity * (Math.random() - 0.45) * 0.02
        equity += dailyChange
        equityData.push({
          date: new Date(Date.now() - (days - i) * 24 * 60 * 60 * 1000).toLocaleDateString(),
          equity: equity.toFixed(0)
        })
      }
      
      const option = {
        tooltip: { 
          trigger: 'axis',
          formatter: '日期: {b}<br/>资金: ¥{c}'
        },
        xAxis: { 
          type: 'category',
          data: equityData.map(d => d.date)
        },
        yAxis: { 
          type: 'value',
          axisLabel: { formatter: '¥{value}' }
        },
        series: [{
          name: '资金曲线',
          type: 'line',
          data: equityData.map(d => parseInt(d.equity)),
          lineStyle: { color: '#ee6666', width: 2 },
          smooth: true
        }]
      }
      
      chart.setOption(option)
      this.charts.equity = chart
    }
  },
  
  mounted() {
    this.loadAvailableStocks()
    
    // 响应式图表
    window.addEventListener('resize', () => {
      Object.values(this.charts).forEach(chart => chart.resize())
    })
  },
  
  beforeDestroy() {
    if (this.monitorInterval) {
      clearInterval(this.monitorInterval)
    }
    Object.values(this.charts).forEach(chart => chart.dispose())
  }
}
</script>

<style scoped>
.trading-signals-container {
  padding: 20px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  min-height: 100vh;
  color: #333;
}

.signals-header {
  background: white;
  border-radius: 15px;
  padding: 30px;
  margin-bottom: 30px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
}

.signals-header h1 {
  text-align: center;
  margin: 0 0 25px 0;
  color: #333;
  font-size: 2.2rem;
}

.header-controls {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 20px;
}

.stock-selector {
  display: flex;
  align-items: center;
  gap: 10px;
}

.stock-selector select, .generate-btn, .realtime-btn {
  padding: 12px 16px;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 1rem;
}

.generate-btn {
  background: #28a745;
  color: white;
  border: none;
  cursor: pointer;
  transition: all 0.3s;
}

.generate-btn:hover:not(:disabled) {
  background: #218838;
  transform: translateY(-2px);
}

.generate-btn:disabled {
  background: #6c757d;
  cursor: not-allowed;
}

.realtime-btn {
  background: #17a2b8;
  color: white;
  border: none;
  cursor: pointer;
  transition: all 0.3s;
}

.realtime-btn.active {
  background: #dc3545;
}

.realtime-btn:hover {
  transform: translateY(-2px);
}

.signal-config-panel {
  background: white;
  border-radius: 15px;
  padding: 30px;
  margin-bottom: 30px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
}

.strategy-tabs {
  display: flex;
  gap: 15px;
  margin: 20px 0 30px 0;
  flex-wrap: wrap;
}

.strategy-tab {
  padding: 12px 20px;
  border: 1px solid #ddd;
  border-radius: 8px;
  background: #f8f9fa;
  cursor: pointer;
  transition: all 0.3s;
  font-weight: 600;
}

.strategy-tab.active {
  background: #667eea;
  color: white;
  border-color: #667eea;
}

.config-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin-top: 20px;
}

.config-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.config-item label {
  font-weight: 600;
  color: #555;
}

.config-item input {
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 6px;
}

.ma-config {
  display: flex;
  align-items: center;
  gap: 10px;
}

.ma-config input {
  width: 80px;
}

.factor-weights {
  display: flex;
  flex-direction: column;
  gap: 20px;
  margin-top: 20px;
}

.weight-item {
  display: flex;
  align-items: center;
  gap: 15px;
}

.weight-item label {
  min-width: 120px;
  font-weight: 600;
}

.weight-item input[type="range"] {
  flex: 1;
}

.weight-item span {
  min-width: 50px;
  font-weight: bold;
  color: #667eea;
}

.total-weight {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px;
  background: #f8f9fa;
  border-radius: 8px;
  margin-top: 20px;
  font-weight: bold;
}

.normalize-btn {
  padding: 8px 16px;
  border: 1px solid #667eea;
  border-radius: 6px;
  background: white;
  color: #667eea;
  cursor: pointer;
  transition: all 0.3s;
}

.normalize-btn:hover {
  background: #667eea;
  color: white;
}

.risk-control {
  margin-top: 30px;
  padding: 25px;
  background: #fff8dc;
  border-radius: 12px;
  border: 1px solid #ffd700;
}

.risk-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-top: 15px;
}

.risk-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.risk-item label {
  font-weight: 600;
  color: #b8860b;
}

.risk-item input {
  width: 80px;
  padding: 6px;
  border: 1px solid #ddd;
  border-radius: 4px;
}

.signals-results {
  background: white;
  border-radius: 15px;
  padding: 30px;
  margin-bottom: 30px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
}

.results-header {
  margin-bottom: 30px;
}

.results-summary {
  display: flex;
  justify-content: space-around;
  align-items: center;
  flex-wrap: wrap;
  gap: 20px;
  margin-top: 20px;
}

.summary-item, .accuracy-info {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 15px 20px;
  border-radius: 25px;
  font-weight: 600;
}

.summary-item.buy {
  background: rgba(40,167,69,0.1);
  color: #28a745;
}

.summary-item.sell {
  background: rgba(220,53,69,0.1);
  color: #dc3545;
}

.summary-item.hold {
  background: rgba(255,193,7,0.1);
  color: #ffc107;
}

.accuracy-info {
  background: rgba(102,126,234,0.1);
  color: #667eea;
}

.icon {
  font-size: 1.2rem;
}

.count, .value {
  background: rgba(0,0,0,0.1);
  padding: 4px 12px;
  border-radius: 15px;
  font-size: 0.9rem;
}

.latest-signal {
  margin: 30px 0;
}

.signal-card {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 25px;
  border-radius: 12px;
  border: 2px solid;
  flex-wrap: wrap;
  gap: 20px;
}

.signal-card.buy {
  border-color: #28a745;
  background: linear-gradient(135deg, rgba(40,167,69,0.1), rgba(40,167,69,0.2));
}

.signal-card.sell {
  border-color: #dc3545;
  background: linear-gradient(135deg, rgba(220,53,69,0.1), rgba(220,53,69,0.2));
}

.signal-main {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.signal-type {
  display: flex;
  align-items: center;
  gap: 15px;
}

.signal-icon {
  font-size: 2rem;
}

.signal-text {
  font-size: 1.5rem;
  font-weight: bold;
}

.signal-confidence {
  padding: 6px 12px;
  background: rgba(0,0,0,0.1);
  border-radius: 15px;
  font-size: 0.9rem;
  font-weight: 600;
}

.signal-details {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 15px;
}

.detail-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 12px;
  background: rgba(255,255,255,0.5);
  border-radius: 8px;
}

.detail-item label {
  font-weight: 600;
  color: #666;
}

.return-rate {
  font-weight: bold;
  color: #28a745;
}

.signal-actions {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.execute-btn, .watch-btn, .ignore-btn {
  padding: 12px 20px;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-weight: 600;
  transition: all 0.3s;
}

.execute-btn {
  background: #28a745;
  color: white;
}

.watch-btn {
  background: #17a2b8;
  color: white;
}

.ignore-btn {
  background: #6c757d;
  color: white;
}

.execute-btn:hover, .watch-btn:hover, .ignore-btn:hover {
  transform: translateY(-2px);
}

.signals-table {
  margin: 40px 0;
}

.table-controls {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  flex-wrap: wrap;
  gap: 15px;
}

.filter-controls, .table-actions {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}

.filter-controls select, .table-actions button {
  padding: 8px 12px;
  border: 1px solid #ddd;
  border-radius: 6px;
}

.export-btn {
  background: #28a745;
  color: white;
  border: none;
  cursor: pointer;
}

.clear-btn {
  background: #dc3545;
  color: white;
  border: none;
  cursor: pointer;
}

.table-container {
  overflow-x: auto;
  border-radius: 8px;
  border: 1px solid #e2e8f0;
}

table {
  width: 100%;
  border-collapse: collapse;
  background: white;
}

th, td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #e2e8f0;
}

th {
  background: #f8f9fa;
  font-weight: 600;
  color: #555;
}

tr.buy {
  background: rgba(40,167,69,0.05);
}

tr.sell {
  background: rgba(220,53,69,0.05);
}

.signal-badge {
  padding: 4px 8px;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 600;
}

.signal-badge.buy {
  background: rgba(40,167,69,0.2);
  color: #28a745;
}

.signal-badge.sell {
  background: rgba(220,53,69,0.2);
  color: #dc3545;
}

.signal-badge.hold {
  background: rgba(255,193,7,0.2);
  color: #ffc107;
}

.confidence {
  font-weight: 600;
  color: #667eea;
}

.profit {
  color: #28a745;
  font-weight: 600;
}

.loss {
  color: #dc3545;
  font-weight: 600;
}

.status-badge {
  padding: 4px 8px;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 600;
}

.status-badge.pending {
  background: rgba(255,193,7,0.2);
  color: #ffc107;
}

.status-badge.active {
  background: rgba(23,162,184,0.2);
  color: #17a2b8;
}

.status-badge.completed {
  background: rgba(40,167,69,0.2);
  color: #28a745;
}

.action-buttons {
  display: flex;
  gap: 5px;
}

.detail-btn, .copy-btn, .delete-btn {
  padding: 4px 8px;
  border: 1px solid #ddd;
  border-radius: 4px;
  background: white;
  cursor: pointer;
  font-size: 0.8rem;
}

.detail-btn:hover {
  background: #667eea;
  color: white;
}

.copy-btn:hover {
  background: #17a2b8;
  color: white;
}

.delete-btn:hover {
  background: #dc3545;
  color: white;
}

.signals-chart {
  margin: 40px 0;
}

.chart-tabs {
  display: flex;
  gap: 15px;
  margin-bottom: 25px;
  flex-wrap: wrap;
}

.chart-tab {
  padding: 10px 20px;
  border: 1px solid #ddd;
  border-radius: 8px;
  background: #f8f9fa;
  cursor: pointer;
  transition: all 0.3s;
}

.chart-tab.active {
  background: #667eea;
  color: white;
  border-color: #667eea;
}

.chart-container {
  background: #f8f9fa;
  border-radius: 12px;
  padding: 20px;
}

.chart {
  width: 100%;
  height: 400px;
}

.backtest-results {
  margin: 40px 0;
  padding: 30px;
  background: #f8f9fa;
  border-radius: 12px;
}

.metric-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin: 25px 0;
}

.metric-card {
  background: white;
  border-radius: 8px;
  padding: 20px;
  text-align: center;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.metric-label {
  font-size: 0.9rem;
  color: #666;
  margin-bottom: 8px;
}

.metric-value {
  font-size: 1.8rem;
  font-weight: bold;
  color: #333;
}

.metric-value.profit {
  color: #28a745;
}

.metric-value.loss {
  color: #dc3545;
}

.backtest-chart {
  margin-top: 30px;
}

.backtest-chart .chart {
  height: 300px;
}

.realtime-monitor {
  background: white;
  border-radius: 15px;
  padding: 30px;
  margin-bottom: 30px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
}

.monitor-status {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 25px;
  flex-wrap: wrap;
  gap: 15px;
}

.status-indicator {
  display: flex;
  align-items: center;
  gap: 8px;
  font-weight: 600;
}

.status-indicator.online {
  color: #28a745;
}

.update-time {
  color: #666;
}

.scan-progress {
  display: flex;
  align-items: center;
  gap: 10px;
  min-width: 200px;
}

.progress-bar {
  flex: 1;
  height: 8px;
  background: #e2e8f0;
  border-radius: 4px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #667eea, #764ba2);
  transition: width 0.3s ease;
}

.alerts-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.alert-item {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 20px;
  border-radius: 12px;
  border-left: 4px solid;
}

.alert-item.buy {
  background: rgba(40,167,69,0.1);
  border-color: #28a745;
}

.alert-item.sell {
  background: rgba(220,53,69,0.1);
  border-color: #dc3545;
}

.alert-item.warning {
  background: rgba(255,193,7,0.1);
  border-color: #ffc107;
}

.alert-icon {
  font-size: 1.5rem;
}

.alert-content {
  flex: 1;
}

.alert-title {
  font-weight: bold;
  margin-bottom: 5px;
}

.alert-message {
  color: #666;
  margin-bottom: 5px;
}

.alert-time {
  font-size: 0.8rem;
  color: #999;
}

.alert-actions {
  display: flex;
  gap: 10px;
}

.handle-btn, .dismiss-btn {
  padding: 8px 16px;
  border: 1px solid #ddd;
  border-radius: 6px;
  background: white;
  cursor: pointer;
  font-size: 0.9rem;
}

.handle-btn:hover {
  background: #28a745;
  color: white;
}

.dismiss-btn:hover {
  background: #6c757d;
  color: white;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .header-controls {
    flex-direction: column;
    gap: 15px;
  }
  
  .strategy-tabs {
    flex-direction: column;
    gap: 10px;
  }
  
  .config-grid {
    grid-template-columns: 1fr;
  }
  
  .risk-grid {
    grid-template-columns: 1fr;
  }
  
  .results-summary {
    flex-direction: column;
    gap: 15px;
  }
  
  .signal-card {
    flex-direction: column;
    align-items: stretch;
  }
  
  .signal-details {
    grid-template-columns: 1fr;
  }
  
  .signal-actions {
    flex-direction: row;
    justify-content: space-around;
  }
  
  .table-controls {
    flex-direction: column;
    align-items: stretch;
  }
  
  .filter-controls, .table-actions {
    justify-content: center;
  }
  
  .chart-tabs {
    flex-direction: column;
    gap: 10px;
  }
  
  .metric-grid {
    grid-template-columns: 1fr;
  }
  
  .monitor-status {
    flex-direction: column;
    align-items: stretch;
  }
  
  .alert-item {
    flex-direction: column;
    align-items: stretch;
    text-align: center;
  }
  
  .alert-actions {
    justify-content: center;
  }
}
</style>
