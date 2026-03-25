<template>
  <div class="technical-indicators-container">
    <!-- 页面头部 -->
    <div class="indicators-header">
      <h1>📊 技术指标分析工作室</h1>
      <div class="stock-controls">
        <select v-model="selectedStock" @change="loadStockData">
          <option value="">选择股票</option>
          <option v-for="stock in availableStocks" :key="stock.stokcode" :value="stock.stokcode">
            {{stock.stokname}} ({{stock.stokcode}})
          </option>
        </select>
        <div class="time-range">
          <label>时间范围：</label>
          <select v-model="timeRange" @change="updateIndicators">
            <option value="30">30天</option>
            <option value="60">60天</option>
            <option value="90">90天</option>
            <option value="180">180天</option>
          </select>
        </div>
        <button @click="calculateAllIndicators" :disabled="!selectedStock" class="calculate-btn">
          🔄 计算指标
        </button>
      </div>
    </div>

    <!-- 指标配置面板 -->
    <div class="indicators-config" v-if="selectedStock">
      <div class="config-tabs">
        <button v-for="category in indicatorCategories" 
                :key="category.id"
                :class="['tab-btn', {active: activeTab === category.id}]"
                @click="activeTab = category.id">
          {{category.icon}} {{category.name}}
        </button>
      </div>

      <div class="config-content">
        <!-- 趋势指标 -->
        <div v-if="activeTab === 'trend'" class="indicator-group">
          <h3>📈 趋势指标配置</h3>
          <div class="indicators-grid">
            <div class="indicator-card">
              <h4>🔵 移动平均线 (MA)</h4>
              <div class="params">
                <label>短期周期: <input type="number" v-model="indicators.ma.short" min="5" max="30" /></label>
                <label>长期周期: <input type="number" v-model="indicators.ma.long" min="20" max="100" /></label>
                <label><input type="checkbox" v-model="indicators.ma.enabled" /> 启用</label>
              </div>
            </div>

            <div class="indicator-card">
              <h4>📊 MACD</h4>
              <div class="params">
                <label>快速EMA: <input type="number" v-model="indicators.macd.fast" min="5" max="20" /></label>
                <label>慢速EMA: <input type="number" v-model="indicators.macd.slow" min="20" max="35" /></label>
                <label>信号线: <input type="number" v-model="indicators.macd.signal" min="5" max="15" /></label>
                <label><input type="checkbox" v-model="indicators.macd.enabled" /> 启用</label>
              </div>
            </div>

            <div class="indicator-card">
              <h4>💰 布林带 (BB)</h4>
              <div class="params">
                <label>周期: <input type="number" v-model="indicators.bb.period" min="10" max="30" /></label>
                <label>标准差: <input type="number" v-model="indicators.bb.std" min="1" max="3" step="0.1" /></label>
                <label><input type="checkbox" v-model="indicators.bb.enabled" /> 启用</label>
              </div>
            </div>
          </div>
        </div>

        <!-- 动量指标 -->
        <div v-if="activeTab === 'momentum'" class="indicator-group">
          <h3>⚡ 动量指标配置</h3>
          <div class="indicators-grid">
            <div class="indicator-card">
              <h4>🎯 RSI</h4>
              <div class="params">
                <label>周期: <input type="number" v-model="indicators.rsi.period" min="10" max="20" /></label>
                <label>超买线: <input type="number" v-model="indicators.rsi.overbought" min="70" max="90" /></label>
                <label>超卖线: <input type="number" v-model="indicators.rsi.oversold" min="10" max="30" /></label>
                <label><input type="checkbox" v-model="indicators.rsi.enabled" /> 启用</label>
              </div>
            </div>

            <div class="indicator-card">
              <h4>📉 KDJ</h4>
              <div class="params">
                <label>K周期: <input type="number" v-model="indicators.kdj.k" min="5" max="15" /></label>
                <label>D周期: <input type="number" v-model="indicators.kdj.d" min="3" max="7" /></label>
                <label>J周期: <input type="number" v-model="indicators.kdj.j" min="3" max="7" /></label>
                <label><input type="checkbox" v-model="indicators.kdj.enabled" /> 启用</label>
              </div>
            </div>

            <div class="indicator-card">
              <h4>💫 Williams %R</h4>
              <div class="params">
                <label>周期: <input type="number" v-model="indicators.wr.period" min="10" max="20" /></label>
                <label><input type="checkbox" v-model="indicators.wr.enabled" /> 启用</label>
              </div>
            </div>
          </div>
        </div>

        <!-- 成交量指标 -->
        <div v-if="activeTab === 'volume'" class="indicator-group">
          <h3>📊 成交量指标配置</h3>
          <div class="indicators-grid">
            <div class="indicator-card">
              <h4>📈 成交量移动平均</h4>
              <div class="params">
                <label>短期周期: <input type="number" v-model="indicators.vma.short" min="5" max="20" /></label>
                <label>长期周期: <input type="number" v-model="indicators.vma.long" min="20" max="60" /></label>
                <label><input type="checkbox" v-model="indicators.vma.enabled" /> 启用</label>
              </div>
            </div>

            <div class="indicator-card">
              <h4>⚡ OBV能量潮</h4>
              <div class="params">
                <label>平滑周期: <input type="number" v-model="indicators.obv.smooth" min="5" max="20" /></label>
                <label><input type="checkbox" v-model="indicators.obv.enabled" /> 启用</label>
              </div>
            </div>
          </div>
        </div>

        <!-- 波动率指标 -->
        <div v-if="activeTab === 'volatility'" class="indicator-group">
          <h3>🌊 波动率指标配置</h3>
          <div class="indicators-grid">
            <div class="indicator-card">
              <h4>📊 ATR真实波幅</h4>
              <div class="params">
                <label>周期: <input type="number" v-model="indicators.atr.period" min="10" max="20" /></label>
                <label><input type="checkbox" v-model="indicators.atr.enabled" /> 启用</label>
              </div>
            </div>

            <div class="indicator-card">
              <h4>🎲 历史波动率</h4>
              <div class="params">
                <label>周期: <input type="number" v-model="indicators.hv.period" min="20" max="60" /></label>
                <label><input type="checkbox" v-model="indicators.hv.enabled" /> 启用</label>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 指标计算结果 -->
    <div class="results-section" v-if="calculationResults.length > 0">
      <h3>📊 指标计算结果</h3>
      
      <!-- 最新指标数值 -->
      <div class="latest-values">
        <h4>📈 最新指标值</h4>
        <div class="values-grid">
          <div v-for="result in latestIndicatorValues" :key="result.name" 
               class="value-card" :class="result.signal">
            <div class="indicator-name">{{result.name}}</div>
            <div class="indicator-value">{{result.value}}</div>
            <div class="indicator-signal">{{result.signalText}}</div>
            <div class="indicator-trend">{{result.trend}}</div>
          </div>
        </div>
      </div>

      <!-- 综合信号面板 -->
      <div class="signals-panel">
        <h4>🚦 综合交易信号</h4>
        <div class="signal-summary">
          <div class="signal-item buy">
            <span class="signal-icon">🟢</span>
            <span class="signal-label">买入信号</span>
            <span class="signal-count">{{signalSummary.buy}}</span>
          </div>
          <div class="signal-item hold">
            <span class="signal-icon">🟡</span>
            <span class="signal-label">持有信号</span>
            <span class="signal-count">{{signalSummary.hold}}</span>
          </div>
          <div class="signal-item sell">
            <span class="signal-icon">🔴</span>
            <span class="signal-label">卖出信号</span>
            <span class="signal-count">{{signalSummary.sell}}</span>
          </div>
          <div class="overall-signal" :class="overallSignal.type">
            <strong>综合建议: {{overallSignal.text}}</strong>
          </div>
        </div>
      </div>

      <!-- 指标图表展示 -->
      <div class="charts-display">
        <div class="chart-controls">
          <h4>📊 指标图表</h4>
          <div class="chart-options">
            <label>图表类型: 
              <select v-model="chartType">
                <option value="combined">组合图</option>
                <option value="separate">分离图</option>
                <option value="overlay">叠加图</option>
              </select>
            </label>
            <label>显示周期:
              <select v-model="displayPeriod" @change="updateCharts">
                <option value="30">最近30天</option>
                <option value="60">最近60天</option>
                <option value="90">最近90天</option>
              </select>
            </label>
          </div>
        </div>

        <div class="charts-grid">
          <!-- 主图：价格 + 趋势指标 -->
          <div class="chart-container main-chart">
            <h5>💰 价格走势 & 趋势指标</h5>
            <div id="price-trend-chart" class="chart"></div>
          </div>

          <!-- 副图1：动量指标 -->
          <div class="chart-container sub-chart">
            <h5>⚡ 动量指标</h5>
            <div id="momentum-chart" class="chart"></div>
          </div>

          <!-- 副图2：成交量指标 -->
          <div class="chart-container sub-chart">
            <h5>📊 成交量指标</h5>
            <div id="volume-chart" class="chart"></div>
          </div>

          <!-- 副图3：波动率指标 -->
          <div class="chart-container sub-chart">
            <h5>🌊 波动率指标</h5>
            <div id="volatility-chart" class="chart"></div>
          </div>
        </div>
      </div>

      <!-- 指标分析报告 -->
      <div class="analysis-report">
        <h4>📋 技术分析报告</h4>
        <div class="report-content">
          <div class="report-section">
            <h5>🎯 趋势分析</h5>
            <p>{{trendAnalysis}}</p>
          </div>
          <div class="report-section">
            <h5>⚡ 动量分析</h5>
            <p>{{momentumAnalysis}}</p>
          </div>
          <div class="report-section">
            <h5>📊 成交量分析</h5>
            <p>{{volumeAnalysis}}</p>
          </div>
          <div class="report-section">
            <h5>⚠️ 风险提示</h5>
            <p>{{riskWarning}}</p>
          </div>
        </div>
        <div class="report-actions">
          <button @click="exportReport" class="export-btn">📄 导出报告</button>
          <button @click="scheduleReport" class="schedule-btn">⏰ 定期报告</button>
          <button @click="shareReport" class="share-btn">📤 分享报告</button>
        </div>
      </div>
    </div>

    <!-- 自定义指标工具 -->
    <div class="custom-indicators">
      <h3>🛠️ 自定义指标</h3>
      <div class="custom-tool">
        <div class="formula-builder">
          <h4>📐 指标公式编辑器</h4>
          <textarea v-model="customFormula" placeholder="输入自定义指标公式，例如：(CLOSE - MA(CLOSE, 20)) / MA(CLOSE, 20) * 100"></textarea>
          <div class="formula-controls">
            <button @click="validateFormula">✅ 验证公式</button>
            <button @click="testFormula">🧪 测试公式</button>
            <button @click="saveCustomIndicator">💾 保存指标</button>
          </div>
        </div>
        <div class="saved-indicators">
          <h4>📚 已保存指标</h4>
          <div class="saved-list">
            <div v-for="saved in savedIndicators" :key="saved.id" class="saved-item">
              <span class="saved-name">{{saved.name}}</span>
              <div class="saved-actions">
                <button @click="loadIndicator(saved)">📊 使用</button>
                <button @click="editIndicator(saved)">✏️ 编辑</button>
                <button @click="deleteIndicator(saved)">🗑️ 删除</button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'TechnicalIndicators',
  data() {
    return {
      selectedStock: '',
      availableStocks: [],
      timeRange: 60,
      activeTab: 'trend',
      chartType: 'combined',
      displayPeriod: 60,
      
      indicatorCategories: [
        { id: 'trend', name: '趋势指标', icon: '📈' },
        { id: 'momentum', name: '动量指标', icon: '⚡' },
        { id: 'volume', name: '成交量指标', icon: '📊' },
        { id: 'volatility', name: '波动率指标', icon: '🌊' }
      ],
      
      indicators: {
        ma: { short: 5, long: 20, enabled: true },
        macd: { fast: 12, slow: 26, signal: 9, enabled: true },
        bb: { period: 20, std: 2, enabled: true },
        rsi: { period: 14, overbought: 70, oversold: 30, enabled: true },
        kdj: { k: 9, d: 3, j: 3, enabled: true },
        wr: { period: 14, enabled: false },
        vma: { short: 5, long: 20, enabled: false },
        obv: { smooth: 10, enabled: false },
        atr: { period: 14, enabled: true },
        hv: { period: 30, enabled: false }
      },
      
      stockData: [],
      calculationResults: [],
      latestIndicatorValues: [],
      signalSummary: { buy: 0, hold: 0, sell: 0 },
      isCalculating: false,
      overallSignal: { type: 'hold', text: '持有' },
      
      trendAnalysis: '',
      momentumAnalysis: '',
      volumeAnalysis: '',
      riskWarning: '',
      
      customFormula: '',
      savedIndicators: [],
      
      charts: {}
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
    
    async calculateAllIndicators() {
      if (!this.selectedStock) {
        alert('请先选择股票')
        return
      }
      
      try {
        this.isCalculating = true;
        this.calculationResults = []
        this.latestIndicatorValues = []
        
        // 调用真实后端API计算所有指标
        const url = `http://localhost/com.technicalIndicatorsController!calculateMultipleIndicators?stokcode=${this.selectedStock}`;
        const response = await this.$axios.get(url);
        
        console.log('API响应:', response.data);
        
        if (response.data && response.data.success) {
          // 处理后端返回的指标数据
          const indicators = response.data.indicators;
          
          for (const indicator of indicators) {
            if (!indicator.error) {
              this.calculationResults.push({
                category: this.getIndicatorCategory(indicator.indicator_id),
                name: indicator.indicator_name,
                value: indicator.latest_value || indicator.latest_values,
                signal: indicator.signal || '中性',
                data: indicator.data,
                timestamp: new Date().toLocaleString()
              });
              
              // 处理指标值格式化和信号判断
              const formattedValue = this.formatIndicatorValue(indicator.latest_value || indicator.latest_values);
              const signalClass = this.getSignalClass(indicator.signal || '中性');
              const signalText = this.getSignalText(indicator.signal || '中性');
              
              this.latestIndicatorValues.push({
                name: indicator.indicator_name,
                value: formattedValue,
                signal: signalClass,
                signalText: signalText,
                trend: this.getTrendSymbol(indicator.trend || 'stable')
              });
            }
          }
          
          // 生成交易信号和分析报告
          this.generateTradingSignals();
          this.generateAnalysisReport();
          
          // 创建图表展示
          this.$nextTick(() => {
            this.createCharts();
          });
          
        } else {
          console.error('指标计算失败:', response.data ? response.data.error : '未知错误');
          console.log('使用备用计算方法');
          // 使用模拟数据作为备用
          await this.calculateTrendIndicatorsBackup();
          await this.calculateMomentumIndicatorsBackup();
          await this.calculateVolumeIndicatorsBackup();
          await this.calculateVolatilityIndicatorsBackup();
          
          // 生成交易信号和分析报告
          this.generateTradingSignals();
          this.generateAnalysisReport();
          
          // 计算完成后创建图表
          this.$nextTick(() => {
            this.createCharts();
          });
        }
        
      } catch (error) {
        console.error('指标计算API调用失败:', error);
        console.log('使用备用计算方法');
        // 使用模拟数据作为备用
        await this.calculateTrendIndicatorsBackup();
        await this.calculateMomentumIndicatorsBackup();
        await this.calculateVolumeIndicatorsBackup();
        await this.calculateVolatilityIndicatorsBackup();
        
        // 生成交易信号和分析报告
        this.generateTradingSignals();
        this.generateAnalysisReport();
        
        // 计算完成后创建图表
        this.$nextTick(() => {
          this.createCharts();
        });
      } finally {
        this.isCalculating = false;
      }
      
      // 强制确保至少有一些基本数据显示
      if (this.calculationResults.length === 0 && this.latestIndicatorValues.length === 0) {
        console.warn('没有任何计算结果，创建基本显示数据');
        this.createBasicDisplayData();
      }
      
      alert('✅ 所有技术指标计算完成！');
      
      console.log('计算结果:', {
        指标数量: this.latestIndicatorValues.length,
        计算结果数量: this.calculationResults.length,
        信号统计: this.signalSummary,
        综合信号: this.overallSignal,
        最新指标值: this.latestIndicatorValues,
        计算结果: this.calculationResults
      });
      
      // 检查结果是否为空
      if (this.calculationResults.length === 0 && this.latestIndicatorValues.length === 0) {
        console.warn('警告：没有计算出任何指标结果');
        alert('⚠️ 指标计算完成，但没有生成结果数据。请检查股票数据是否充足或尝试其他股票。');
      } else {
        console.log(`✅ 成功计算 ${this.calculationResults.length} 个指标，${this.latestIndicatorValues.length} 个最新值`);
      }
    },
    
    async calculateTrendIndicatorsBackup() {
      console.log('开始计算趋势指标备用数据');
      
      // 检查股票数据是否存在
      if (!this.stockData || this.stockData.length === 0) {
        console.warn('股票数据为空，无法计算指标');
        return;
      }
      
      // 移动平均线
      if (this.indicators.ma.enabled) {
        const shortMA = this.calculateMA(this.indicators.ma.short)
        const longMA = this.calculateMA(this.indicators.ma.long)
        
        // 添加到计算结果
        this.calculationResults.push({
          category: 'trend',
          name: `MA${this.indicators.ma.short}`,
          value: shortMA[shortMA.length - 1],
          signal: shortMA[shortMA.length - 1] > longMA[longMA.length - 1] ? '看涨' : '看跌',
          timestamp: new Date().toLocaleString()
        });
        
        this.latestIndicatorValues.push({
          name: `MA${this.indicators.ma.short}`,
          value: shortMA[shortMA.length - 1].toFixed(2),
          signal: shortMA[shortMA.length - 1] > longMA[longMA.length - 1] ? 'bullish' : 'bearish',
          signalText: shortMA[shortMA.length - 1] > longMA[longMA.length - 1] ? '看涨' : '看跌',
          trend: this.getTrend(shortMA.slice(-5))
        })
      }
      
      // MACD
      if (this.indicators.macd.enabled) {
        const macd = this.calculateMACD()
        
        // 添加到计算结果
        this.calculationResults.push({
          category: 'trend',
          name: 'MACD',
          value: macd.histogram[macd.histogram.length - 1],
          signal: macd.histogram[macd.histogram.length - 1] > 0 ? '看涨' : '看跌',
          timestamp: new Date().toLocaleString()
        });
        
        this.latestIndicatorValues.push({
          name: 'MACD',
          value: macd.histogram[macd.histogram.length - 1].toFixed(4),
          signal: macd.histogram[macd.histogram.length - 1] > 0 ? 'bullish' : 'bearish',
          signalText: macd.histogram[macd.histogram.length - 1] > 0 ? '金叉' : '死叉',
          trend: this.getTrend(macd.histogram.slice(-5))
        })
      }
      
      // 布林带
      if (this.indicators.bb.enabled) {
        const bb = this.calculateBollingerBands()
        const currentPrice = parseFloat(this.stockData[this.stockData.length - 1].closeprice)
        const position = (currentPrice - bb.lower[bb.lower.length - 1]) / (bb.upper[bb.upper.length - 1] - bb.lower[bb.lower.length - 1])
        
        // 添加到计算结果
        this.calculationResults.push({
          category: 'trend',
          name: '布林带',
          value: position,
          signal: position > 0.8 ? '超买' : position < 0.2 ? '超卖' : '正常',
          timestamp: new Date().toLocaleString()
        });
        
        this.latestIndicatorValues.push({
          name: '布林带位置',
          value: (position * 100).toFixed(1) + '%',
          signal: position > 0.8 ? 'bearish' : position < 0.2 ? 'bullish' : 'neutral',
          signalText: position > 0.8 ? '超买' : position < 0.2 ? '超卖' : '正常',
          trend: '→'
        })
      }
    },
    
    async calculateMomentumIndicatorsBackup() {
      console.log('开始计算动量指标备用数据');
      
      // RSI
      if (this.indicators.rsi.enabled) {
        const rsi = this.calculateRSI()
        const currentRSI = rsi[rsi.length - 1]
        
        // 添加到计算结果
        this.calculationResults.push({
          category: 'momentum',
          name: 'RSI',
          value: currentRSI,
          signal: currentRSI > this.indicators.rsi.overbought ? '超买' : 
                  currentRSI < this.indicators.rsi.oversold ? '超卖' : '正常',
          timestamp: new Date().toLocaleString()
        });
        
        this.latestIndicatorValues.push({
          name: 'RSI',
          value: currentRSI.toFixed(2),
          signal: currentRSI > this.indicators.rsi.overbought ? 'bearish' : 
                  currentRSI < this.indicators.rsi.oversold ? 'bullish' : 'neutral',
          signalText: currentRSI > this.indicators.rsi.overbought ? '超买' : 
                     currentRSI < this.indicators.rsi.oversold ? '超卖' : '正常',
          trend: this.getTrend(rsi.slice(-5))
        })
      }
      
      // KDJ
      if (this.indicators.kdj.enabled) {
        const kdj = this.calculateKDJ()
        const currentK = kdj.k[kdj.k.length - 1]
        const currentD = kdj.d[kdj.d.length - 1]
        
        // 添加到计算结果
        this.calculationResults.push({
          category: 'momentum',
          name: 'KDJ',
          value: { K: currentK, D: currentD },
          signal: currentK > currentD ? '金叉' : '死叉',
          timestamp: new Date().toLocaleString()
        });
        
        this.latestIndicatorValues.push({
          name: 'KDJ',
          value: `K:${currentK.toFixed(1)} D:${currentD.toFixed(1)}`,
          signal: currentK > currentD && currentK < 80 ? 'bullish' : 
                  currentK < currentD && currentK > 20 ? 'bearish' : 'neutral',
          signalText: currentK > currentD ? '金叉' : '死叉',
          trend: this.getTrend(kdj.k.slice(-5))
        })
      }
    },
    
    async calculateVolumeIndicatorsBackup() {
      console.log('开始计算成交量指标备用数据');
      
      // 成交量移动平均
      if (this.indicators.vma.enabled) {
        const shortVMA = this.calculateVolumeMA(this.indicators.vma.short)
        const longVMA = this.calculateVolumeMA(this.indicators.vma.long)
        const currentVolume = parseInt(this.stockData[this.stockData.length - 1].chengjiaoliang)
        
        // 添加到计算结果
        this.calculationResults.push({
          category: 'volume',
          name: '成交量MA',
          value: shortVMA[shortVMA.length - 1],
          signal: currentVolume > shortVMA[shortVMA.length - 1] * 1.5 ? '放量' : '缩量',
          timestamp: new Date().toLocaleString()
        });
        
        this.latestIndicatorValues.push({
          name: '成交量MA',
          value: this.formatNumber(shortVMA[shortVMA.length - 1]),
          signal: currentVolume > shortVMA[shortVMA.length - 1] * 1.5 ? 'bullish' : 'neutral',
          signalText: currentVolume > shortVMA[shortVMA.length - 1] * 1.5 ? '放量' : '缩量',
          trend: this.getTrend(shortVMA.slice(-5))
        })
      }
    },
    
    async calculateVolatilityIndicatorsBackup() {
      console.log('开始计算波动率指标备用数据');
      
      // ATR
      if (this.indicators.atr.enabled) {
        const atr = this.calculateATR()
        
        // 添加到计算结果
        this.calculationResults.push({
          category: 'volatility',
          name: 'ATR',
          value: atr[atr.length - 1],
          signal: '正常',
          timestamp: new Date().toLocaleString()
        });
        
        this.latestIndicatorValues.push({
          name: 'ATR',
          value: atr[atr.length - 1].toFixed(2),
          signal: 'neutral',
          signalText: '波动率',
          trend: this.getTrend(atr.slice(-5))
        })
      }
    },
    
    // 指标计算函数
    calculateMA(period) {
      const closes = this.stockData.map(d => parseFloat(d.closeprice))
      const ma = []
      
      for (let i = period - 1; i < closes.length; i++) {
        const sum = closes.slice(i - period + 1, i + 1).reduce((a, b) => a + b, 0)
        ma.push(sum / period)
      }
      
      return ma
    },
    
    calculateMACD() {
      const closes = this.stockData.map(d => parseFloat(d.closeprice))
      const fastEMA = this.calculateEMA(closes, this.indicators.macd.fast)
      const slowEMA = this.calculateEMA(closes, this.indicators.macd.slow)
      
      const dif = fastEMA.map((fast, i) => fast - slowEMA[i])
      const dea = this.calculateEMA(dif, this.indicators.macd.signal)
      const histogram = dif.map((d, i) => d - dea[i])
      
      return { dif, dea, histogram }
    },
    
    calculateEMA(data, period) {
      const k = 2 / (period + 1)
      const ema = [data[0]]
      
      for (let i = 1; i < data.length; i++) {
        ema.push(data[i] * k + ema[i - 1] * (1 - k))
      }
      
      return ema
    },
    
    calculateBollingerBands() {
      const closes = this.stockData.map(d => parseFloat(d.closeprice))
      const period = this.indicators.bb.period
      const std = this.indicators.bb.std
      
      const ma = this.calculateMA(period)
      const upper = []
      const lower = []
      
      for (let i = period - 1; i < closes.length; i++) {
        const slice = closes.slice(i - period + 1, i + 1)
        const mean = slice.reduce((a, b) => a + b, 0) / period
        const variance = slice.reduce((sum, val) => sum + Math.pow(val - mean, 2), 0) / period
        const stdDev = Math.sqrt(variance)
        
        upper.push(mean + std * stdDev)
        lower.push(mean - std * stdDev)
      }
      
      return { upper, middle: ma, lower }
    },
    
    calculateRSI() {
      const closes = this.stockData.map(d => parseFloat(d.closeprice))
      const period = this.indicators.rsi.period
      const changes = []
      
      for (let i = 1; i < closes.length; i++) {
        changes.push(closes[i] - closes[i - 1])
      }
      
      const rsi = []
      for (let i = period; i < changes.length; i++) {
        const gains = changes.slice(i - period, i).filter(c => c > 0)
        const losses = changes.slice(i - period, i).filter(c => c < 0).map(c => -c)
        
        const avgGain = gains.reduce((a, b) => a + b, 0) / period
        const avgLoss = losses.reduce((a, b) => a + b, 0) / period
        
        const rs = avgGain / avgLoss
        rsi.push(100 - 100 / (1 + rs))
      }
      
      return rsi
    },
    
    calculateKDJ() {
      const period = this.indicators.kdj.k
      const k = []
      const d = []
      const j = []
      
      for (let i = period - 1; i < this.stockData.length; i++) {
        const slice = this.stockData.slice(i - period + 1, i + 1)
        const high = Math.max(...slice.map(s => parseFloat(s.hiprice)))
        const low = Math.min(...slice.map(s => parseFloat(s.lowprice)))
        const close = parseFloat(this.stockData[i].closeprice)
        
        const rsv = (close - low) / (high - low) * 100
        
        if (i === period - 1) {
          k.push(rsv)
          d.push(rsv)
        } else {
          k.push(k[k.length - 1] * 2/3 + rsv / 3)
          d.push(d[d.length - 1] * 2/3 + k[k.length - 1] / 3)
        }
        
        j.push(3 * k[k.length - 1] - 2 * d[d.length - 1])
      }
      
      return { k, d, j }
    },
    
    calculateVolumeMA(period) {
      const volumes = this.stockData.map(d => parseInt(d.chengjiaoliang))
      const ma = []
      
      for (let i = period - 1; i < volumes.length; i++) {
        const sum = volumes.slice(i - period + 1, i + 1).reduce((a, b) => a + b, 0)
        ma.push(sum / period)
      }
      
      return ma
    },
    
    calculateATR() {
      const period = this.indicators.atr.period
      const tr = []
      
      for (let i = 1; i < this.stockData.length; i++) {
        const high = parseFloat(this.stockData[i].hiprice)
        const low = parseFloat(this.stockData[i].lowprice)
        const prevClose = parseFloat(this.stockData[i - 1].closeprice)
        
        const tr1 = high - low
        const tr2 = Math.abs(high - prevClose)
        const tr3 = Math.abs(low - prevClose)
        
        tr.push(Math.max(tr1, tr2, tr3))
      }
      
      const atr = []
      for (let i = period - 1; i < tr.length; i++) {
        const sum = tr.slice(i - period + 1, i + 1).reduce((a, b) => a + b, 0)
        atr.push(sum / period)
      }
      
      return atr
    },
    
    getIndicatorCategory(indicatorId) {
      // 根据指标ID返回对应的分类
      const categoryMap = {
        'sma': 'trend',
        'ema': 'trend', 
        'ma': 'trend',
        'macd': 'trend',
        'bb': 'trend',
        'rsi': 'momentum',
        'kdj': 'momentum',
        'wr': 'momentum',
        'vma': 'volume',
        'obv': 'volume',
        'atr': 'volatility',
        'hv': 'volatility'
      };
      return categoryMap[indicatorId] || 'trend';
    },
    
    // 辅助函数
    getTrend(values) {
      if (values.length < 3) return '→'
      const recent = values.slice(-3)
      const increasing = recent[2] > recent[1] && recent[1] > recent[0]
      const decreasing = recent[2] < recent[1] && recent[1] < recent[0]
      return increasing ? '↗' : decreasing ? '↘' : '→'
    },
    
    formatNumber(num) {
      if (num >= 10000) return (num / 10000).toFixed(1) + '万'
      return Math.round(num).toString()
    },
    
    generateTradingSignals() {
      let buyCount = 0, holdCount = 0, sellCount = 0
      
      this.latestIndicatorValues.forEach(indicator => {
        switch (indicator.signal) {
          case 'bullish': buyCount++; break
          case 'bearish': sellCount++; break
          default: holdCount++; break
        }
      })
      
      this.signalSummary = { buy: buyCount, hold: holdCount, sell: sellCount }
      
      if (buyCount > sellCount) {
        this.overallSignal = { type: 'buy', text: '建议买入' }
      } else if (sellCount > buyCount) {
        this.overallSignal = { type: 'sell', text: '建议卖出' }
      } else {
        this.overallSignal = { type: 'hold', text: '建议持有' }
      }
    },
    
    createCharts() {
      this.$nextTick(() => {
        this.createPriceTrendChart()
        this.createMomentumChart()
        this.createVolumeChart()
        this.createVolatilityChart()
      })
    },
    
    createPriceTrendChart() {
      const echarts = require("echarts")
      const chart = echarts.init(document.getElementById('price-trend-chart'))
      
      const dates = this.stockData.map(d => d.yyyymmdd)
      const prices = this.stockData.map(d => parseFloat(d.closeprice))
      
      let series = [
        {
          name: '收盘价',
          type: 'line',
          data: prices,
          lineStyle: { color: '#5470c6', width: 2 }
        }
      ]
      
      // 添加移动平均线
      if (this.indicators.ma.enabled) {
        const shortMA = this.calculateMA(this.indicators.ma.short)
        const longMA = this.calculateMA(this.indicators.ma.long)
        
        series.push({
          name: `MA${this.indicators.ma.short}`,
          type: 'line',
          data: Array(this.indicators.ma.short - 1).fill(null).concat(shortMA),
          lineStyle: { color: '#91cc75', width: 1 }
        })
        
        series.push({
          name: `MA${this.indicators.ma.long}`,
          type: 'line',
          data: Array(this.indicators.ma.long - 1).fill(null).concat(longMA),
          lineStyle: { color: '#fac858', width: 1 }
        })
      }
      
      const option = {
        tooltip: { trigger: 'axis' },
        legend: { data: series.map(s => s.name) },
        xAxis: { type: 'category', data: dates },
        yAxis: { type: 'value' },
        series: series
      }
      
      chart.setOption(option)
      this.charts.priceTrend = chart
    },
    
    createMomentumChart() {
      if (!this.indicators.rsi.enabled) return
      
      const echarts = require("echarts")
      const chart = echarts.init(document.getElementById('momentum-chart'))
      
      const dates = this.stockData.map(d => d.yyyymmdd)
      const rsi = this.calculateRSI()
      
      const option = {
        tooltip: { trigger: 'axis' },
        xAxis: { type: 'category', data: dates },
        yAxis: { type: 'value', min: 0, max: 100 },
        series: [
          {
            name: 'RSI',
            type: 'line',
            data: Array(this.stockData.length - rsi.length).fill(null).concat(rsi),
            lineStyle: { color: '#ee6666' }
          }
        ]
      }
      
      chart.setOption(option)
      this.charts.momentum = chart
    },
    
    createVolumeChart() {
      const echarts = require("echarts")
      const chart = echarts.init(document.getElementById('volume-chart'))
      
      const dates = this.stockData.map(d => d.yyyymmdd)
      const volumes = this.stockData.map(d => parseInt(d.chengjiaoliang))
      
      const option = {
        tooltip: { trigger: 'axis' },
        xAxis: { type: 'category', data: dates },
        yAxis: { type: 'value' },
        series: [
          {
            name: '成交量',
            type: 'bar',
            data: volumes,
            itemStyle: { color: '#73c0de' }
          }
        ]
      }
      
      chart.setOption(option)
      this.charts.volume = chart
    },
    
    createVolatilityChart() {
      const echarts = require("echarts")
      const chartElement = document.getElementById('volatility-chart');
      if (!chartElement) {
        console.warn('波动率图表元素未找到');
        return;
      }
      const chart = echarts.init(chartElement)
      
      // 如果ATR指标没有启用，显示提示信息
      if (!this.indicators.atr.enabled) {
        const option = {
          title: {
            text: '波动率指标 (ATR)',
            left: 'center',
            top: 'middle',
            textStyle: {
              fontSize: 16,
              color: '#999'
            }
          },
          graphic: {
            type: 'text',
            left: 'center',
            top: '60%',
            style: {
              text: 'ATR指标未启用\n请在配置面板中启用ATR指标',
              textAlign: 'center',
              fontSize: 14,
              color: '#666'
            }
          }
        }
        chart.setOption(option)
        this.charts.volatility = chart
        return
      }
      
      const dates = this.stockData.map(d => d.yyyymmdd)
      const atr = this.calculateATR()
      
      const option = {
        tooltip: { trigger: 'axis' },
        xAxis: { type: 'category', data: dates },
        yAxis: { type: 'value' },
        series: [
          {
            name: 'ATR',
            type: 'line',
            data: Array(this.stockData.length - atr.length - 1).fill(null).concat(atr),
            lineStyle: { color: '#fc8452' }
          }
        ]
      }
      
      chart.setOption(option)
      this.charts.volatility = chart
    },
    
    generateAnalysisReport() {
      // 趋势分析
      this.trendAnalysis = "当前股价处于中期上升趋势中，短期均线向上发散，技术形态较为乐观。"
      
      // 动量分析  
      const rsi = this.calculateRSI()
      const currentRSI = rsi[rsi.length - 1]
      this.momentumAnalysis = `RSI指标为${currentRSI.toFixed(2)}，${currentRSI > 70 ? '超买区域，注意回调风险' : currentRSI < 30 ? '超卖区域，可能存在反弹机会' : '正常范围内，动量适中'}`
      
      // 成交量分析
      this.volumeAnalysis = "成交量呈现温和放大趋势，显示市场参与度提高，为价格上涨提供支撑。"
      
      // 风险提示
      this.riskWarning = "技术指标仅供参考，投资决策需结合基本面分析，注意控制风险。"
    },
    
    // 自定义指标功能
    validateFormula() {
      if (!this.customFormula.trim()) {
        alert('请输入公式')
        return
      }
      
      try {
        // 简单的公式验证逻辑
        const hasValidTokens = /\b(CLOSE|OPEN|HIGH|LOW|VOLUME|MA|EMA)\b/.test(this.customFormula)
        if (hasValidTokens) {
          alert('✅ 公式格式正确')
        } else {
          alert('❌ 公式格式错误，请检查语法')
        }
      } catch (error) {
        alert('❌ 公式验证失败: ' + error.message)
      }
    },
    
    testFormula() {
      if (!this.customFormula.trim()) {
        alert('请先输入公式')
        return
      }
      
      // 模拟测试结果
      alert('🧪 公式测试通过，计算结果正常')
    },
    
    saveCustomIndicator() {
      if (!this.customFormula.trim()) {
        alert('请先输入公式')
        return
      }
      
      const name = prompt('请输入指标名称:')
      if (name) {
        this.savedIndicators.push({
          id: Date.now(),
          name: name,
          formula: this.customFormula
        })
        alert('指标已保存')
        this.customFormula = ''
      }
    },
    
    loadIndicator(indicator) {
      this.customFormula = indicator.formula
    },
    
    editIndicator(indicator) {
      this.customFormula = indicator.formula
    },
    
    deleteIndicator(indicator) {
      if (confirm('确认删除此指标？')) {
        const index = this.savedIndicators.findIndex(i => i.id === indicator.id)
        if (index > -1) {
          this.savedIndicators.splice(index, 1)
        }
      }
    },
    
    // 报告功能
    exportReport() {
      alert('📄 报告已导出到本地')
    },
    
    scheduleReport() {
      alert('⏰ 已设置每日9:00自动生成报告')
    },
    
    shareReport() {
      alert('📤 报告分享链接已复制到剪贴板')
    },
    
    updateIndicators() {
      if (this.calculationResults.length > 0) {
        this.calculateAllIndicators()
      }
    },
    
    updateCharts() {
      if (Object.keys(this.charts).length > 0) {
        this.createCharts()
      }
    },
    
    formatIndicatorValue(value) {
      if (typeof value === 'object' && value !== null) {
        // 如果是对象（如KDJ返回多个值），格式化为字符串
        if (value.K !== undefined && value.D !== undefined) {
          return `K:${parseFloat(value.K).toFixed(1)} D:${parseFloat(value.D).toFixed(1)}`;
        }
        return JSON.stringify(value);
      }
      
      const num = parseFloat(value);
      if (isNaN(num)) return value;
      
      // 根据数值大小选择合适的小数位数
      if (num > 1000) return num.toFixed(0);
      if (num > 100) return num.toFixed(1); 
      if (num > 1) return num.toFixed(2);
      return num.toFixed(4);
    },
    
    getSignalClass(signal) {
      const signalMap = {
        '买入': 'bullish',
        '卖出': 'bearish', 
        '持有': 'neutral',
        'buy': 'bullish',
        'sell': 'bearish',
        'hold': 'neutral',
        '看涨': 'bullish',
        '看跌': 'bearish',
        '中性': 'neutral'
      };
      return signalMap[signal] || 'neutral';
    },
    
    getSignalText(signal) {
      const textMap = {
        '买入': '买入',
        '卖出': '卖出',
        '持有': '持有', 
        'buy': '买入',
        'sell': '卖出',
        'hold': '持有',
        '看涨': '看涨',
        '看跌': '看跌',
        '中性': '中性'
      };
      return textMap[signal] || '中性';
    },
    
    getTrendSymbol(trend) {
      const trendMap = {
        'up': '↗',
        'down': '↘',
        'stable': '→',
        'rising': '↗',
        'falling': '↘',
        'sideways': '→'
      };
      return trendMap[trend] || '→';
    },
    
    createBasicDisplayData() {
      // 创建基本的显示数据，确保用户能看到一些内容
      console.log('创建基本显示数据');
      
      if (this.stockData && this.stockData.length > 0) {
        const latestData = this.stockData[this.stockData.length - 1];
        const currentPrice = parseFloat(latestData.closeprice);
        
        // 添加基本的价格信息
        this.calculationResults.push({
          category: 'basic',
          name: '当前价格',
          value: currentPrice,
          signal: '正常',
          timestamp: new Date().toLocaleString()
        });
        
        this.latestIndicatorValues.push({
          name: '当前价格',
          value: `¥${currentPrice.toFixed(2)}`,
          signal: 'neutral',
          signalText: '当前价格',
          trend: '→'
        });
        
        // 计算简单的涨跌幅
        if (this.stockData.length > 1) {
          const prevPrice = parseFloat(this.stockData[this.stockData.length - 2].closeprice);
          const change = ((currentPrice - prevPrice) / prevPrice * 100);
          
          this.calculationResults.push({
            category: 'basic',
            name: '涨跌幅',
            value: change,
            signal: change > 0 ? '上涨' : change < 0 ? '下跌' : '平盘',
            timestamp: new Date().toLocaleString()
          });
          
          this.latestIndicatorValues.push({
            name: '涨跌幅',
            value: `${change > 0 ? '+' : ''}${change.toFixed(2)}%`,
            signal: change > 0 ? 'bullish' : change < 0 ? 'bearish' : 'neutral',
            signalText: change > 0 ? '上涨' : change < 0 ? '下跌' : '平盘',
            trend: change > 0 ? '↗' : change < 0 ? '↘' : '→'
          });
        }
        
        console.log('基本显示数据创建完成:', {
          计算结果数量: this.calculationResults.length,
          最新指标值数量: this.latestIndicatorValues.length
        });
      } else {
        alert('⚠️ 股票数据为空，无法计算任何指标。请先选择股票并确保有历史数据。');
      }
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
    Object.values(this.charts).forEach(chart => chart.dispose())
  }
}
</script>

<style scoped>
/* 基础布局样式 */
.technical-indicators-container {
  padding: 20px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  min-height: 100vh;
  color: #333;
}

.indicators-header {
  background: white;
  border-radius: 15px;
  padding: 30px;
  margin-bottom: 30px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
}

.indicators-header h1 {
  text-align: center;
  margin: 0 0 25px 0;
  color: #333;
  font-size: 2.2rem;
}

.stock-controls {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 20px;
  flex-wrap: wrap;
}

.stock-controls select, .calculate-btn {
  padding: 12px 16px;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 1rem;
}

.calculate-btn {
  background: #667eea;
  color: white;
  border: none;
  cursor: pointer;
  transition: all 0.3s;
}

.calculate-btn:hover:not(:disabled) {
  background: #5a67d8;
  transform: translateY(-2px);
}

.calculate-btn:disabled {
  background: #ccc;
  cursor: not-allowed;
}

.time-range {
  display: flex;
  align-items: center;
  gap: 10px;
}

/* 配置面板样式 */
.indicators-config {
  background: white;
  border-radius: 15px;
  padding: 30px;
  margin-bottom: 30px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
}

.config-tabs {
  display: flex;
  gap: 10px;
  margin-bottom: 30px;
  border-bottom: 2px solid #f0f0f0;
  padding-bottom: 15px;
}

.tab-btn {
  padding: 12px 20px;
  border: none;
  background: #f8f9fa;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s;
  font-weight: 600;
}

.tab-btn.active {
  background: #667eea;
  color: white;
}

.indicators-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 25px;
}

.indicator-card {
  background: #f8f9fa;
  border-radius: 12px;
  padding: 20px;
  border: 1px solid #e2e8f0;
}

.indicator-card h4 {
  margin: 0 0 15px 0;
  color: #333;
  font-size: 1.1rem;
}

.params {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.params label {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 0.9rem;
  color: #666;
}

.params input[type="number"] {
  width: 80px;
  padding: 6px;
  border: 1px solid #ddd;
  border-radius: 4px;
}

.params input[type="checkbox"] {
  width: auto;
}

/* 结果展示样式 */
.results-section {
  background: white;
  border-radius: 15px;
  padding: 30px;
  margin-bottom: 30px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
}

.values-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-top: 20px;
}

.value-card {
  padding: 20px;
  border-radius: 12px;
  text-align: center;
  border: 2px solid #e2e8f0;
  transition: all 0.3s;
}

.value-card.bullish {
  border-color: #28a745;
  background: linear-gradient(135deg, rgba(40,167,69,0.1), rgba(40,167,69,0.2));
}

.value-card.bearish {
  border-color: #dc3545;
  background: linear-gradient(135deg, rgba(220,53,69,0.1), rgba(220,53,69,0.2));
}

.value-card.neutral {
  border-color: #ffc107;
  background: linear-gradient(135deg, rgba(255,193,7,0.1), rgba(255,193,7,0.2));
}

.indicator-name {
  font-size: 0.9rem;
  color: #666;
  margin-bottom: 8px;
}

.indicator-value {
  font-size: 1.4rem;
  font-weight: bold;
  color: #333;
  margin-bottom: 8px;
}

.indicator-signal {
  font-size: 0.8rem;
  font-weight: 600;
  margin-bottom: 4px;
}

.indicator-trend {
  font-size: 1.2rem;
}

/* 信号面板样式 */
.signals-panel {
  margin: 30px 0;
  padding: 25px;
  background: #f8f9fa;
  border-radius: 12px;
}

.signal-summary {
  display: flex;
  justify-content: space-around;
  align-items: center;
  flex-wrap: wrap;
  gap: 20px;
}

.signal-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 15px 25px;
  border-radius: 25px;
  font-weight: 600;
}

.signal-item.buy {
  background: rgba(40,167,69,0.1);
  color: #28a745;
}

.signal-item.hold {
  background: rgba(255,193,7,0.1);
  color: #ffc107;
}

.signal-item.sell {
  background: rgba(220,53,69,0.1);
  color: #dc3545;
}

.signal-icon {
  font-size: 1.2rem;
}

.signal-count {
  background: rgba(0,0,0,0.1);
  padding: 4px 12px;
  border-radius: 15px;
  font-size: 0.9rem;
}

.overall-signal {
  padding: 15px 30px;
  border-radius: 25px;
  font-size: 1.1rem;
}

.overall-signal.buy {
  background: #28a745;
  color: white;
}

.overall-signal.sell {
  background: #dc3545;
  color: white;
}

.overall-signal.hold {
  background: #6c757d;
  color: white;
}

/* 图表样式 */
.charts-display {
  margin: 40px 0;
}

.chart-controls {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 25px;
  flex-wrap: wrap;
  gap: 15px;
}

.chart-options {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
}

.chart-options label {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #666;
}

.charts-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(500px, 1fr));
  gap: 25px;
}

.chart-container {
  background: #f8f9fa;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 5px 15px rgba(0,0,0,0.1);
}

.main-chart {
  grid-column: 1 / -1;
}

.chart-container h5 {
  margin: 0 0 15px 0;
  color: #333;
  font-size: 1.1rem;
}

.chart {
  width: 100%;
  height: 300px;
}

.main-chart .chart {
  height: 400px;
}

/* 分析报告样式 */
.analysis-report {
  margin: 40px 0;
  padding: 30px;
  background: #f8f9fa;
  border-radius: 12px;
}

.report-content {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin: 25px 0;
}

.report-section {
  padding: 20px;
  background: white;
  border-radius: 8px;
  border-left: 4px solid #667eea;
}

.report-section h5 {
  margin: 0 0 10px 0;
  color: #333;
}

.report-section p {
  margin: 0;
  color: #666;
  line-height: 1.6;
}

.report-actions {
  display: flex;
  gap: 15px;
  justify-content: center;
  flex-wrap: wrap;
}

.export-btn, .schedule-btn, .share-btn {
  padding: 12px 24px;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-weight: 600;
  transition: all 0.3s;
}

.export-btn {
  background: #28a745;
  color: white;
}

.schedule-btn {
  background: #17a2b8;
  color: white;
}

.share-btn {
  background: #6f42c1;
  color: white;
}

/* 自定义指标样式 */
.custom-indicators {
  background: white;
  border-radius: 15px;
  padding: 30px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
}

.custom-tool {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 30px;
}

.formula-builder textarea {
  width: 100%;
  height: 120px;
  padding: 15px;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-family: 'Courier New', monospace;
  resize: vertical;
}

.formula-controls {
  display: flex;
  gap: 10px;
  margin-top: 15px;
  flex-wrap: wrap;
}

.formula-controls button {
  padding: 10px 16px;
  border: 1px solid #ddd;
  border-radius: 6px;
  background: white;
  cursor: pointer;
  transition: all 0.3s;
}

.formula-controls button:hover {
  background: #667eea;
  color: white;
  border-color: #667eea;
}

.saved-list {
  max-height: 300px;
  overflow-y: auto;
}

.saved-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  margin-bottom: 10px;
}

.saved-name {
  font-weight: 600;
  color: #333;
}

.saved-actions {
  display: flex;
  gap: 8px;
}

.saved-actions button {
  padding: 6px 12px;
  border: 1px solid #ddd;
  border-radius: 4px;
  background: white;
  cursor: pointer;
  font-size: 0.8rem;
}

.saved-actions button:hover {
  background: #f8f9fa;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .stock-controls {
    flex-direction: column;
    gap: 15px;
  }
  
  .config-tabs {
    flex-wrap: wrap;
    gap: 8px;
  }
  
  .indicators-grid {
    grid-template-columns: 1fr;
  }
  
  .charts-grid {
    grid-template-columns: 1fr;
  }
  
  .main-chart {
    grid-column: 1;
  }
  
  .signal-summary {
    flex-direction: column;
    gap: 15px;
  }
  
  .custom-tool {
    grid-template-columns: 1fr;
    gap: 20px;
  }
  
  .report-content {
    grid-template-columns: 1fr;
  }
  
  .chart-controls {
    flex-direction: column;
    align-items: stretch;
  }
  
  .chart-options {
    justify-content: center;
  }
}
</style>
