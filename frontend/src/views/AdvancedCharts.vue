<template>
  <div class="charts-container">
    <!-- 页面头部 -->
    <div class="charts-header">
      <h1>📊 {{stockName}} - 高级数据分析</h1>
      <div class="stock-info">
        <span class="stock-code">{{stockCode}}</span>
        <span class="update-time">更新时间: {{updateTime}}</span>
      </div>
    </div>

    <!-- 图表网格容器 -->
    <div class="charts-grid">
      <!-- K线图 - 增强版 -->
      <div class="chart-item large">
        <div class="chart-title">
          <h3>📈 K线图分析</h3>
          <div class="chart-controls">
            <button @click="switchKlineType('candlestick')" :class="{'active': klineType === 'candlestick'}">蜡烛图</button>
            <button @click="switchKlineType('line')" :class="{'active': klineType === 'line'}">折线图</button>
          </div>
        </div>
        <div :id="'kline-chart'" class="chart-dom"></div>
      </div>

      <!-- 成交量柱状图 -->
      <div class="chart-item medium">
        <div class="chart-title">
          <h3>📊 成交量分析</h3>
        </div>
        <div id="volume-chart" class="chart-dom"></div>
      </div>

      <!-- 价格变化散点图 -->
      <div class="chart-item medium">
        <div class="chart-title">
          <h3>💫 价格散点分析</h3>
        </div>
        <div id="scatter-chart" class="chart-dom"></div>
      </div>

      <!-- 技术指标雷达图 -->
      <div class="chart-item medium">
        <div class="chart-title">
          <h3>🎯 技术指标雷达</h3>
        </div>
        <div id="radar-chart" class="chart-dom"></div>
      </div>

      <!-- 收益分布饼图 -->
      <div class="chart-item medium">
        <div class="chart-title">
          <h3>🥧 收益分布</h3>
        </div>
        <div id="pie-chart" class="chart-dom"></div>
      </div>

      <!-- 实时指标仪表盘 -->
      <div class="chart-item small">
        <div class="chart-title">
          <h3>⚡ 涨跌幅</h3>
        </div>
        <div id="gauge-chart" class="chart-dom"></div>
      </div>

      <!-- RSI指标仪表盘 -->
      <div class="chart-item small">
        <div class="chart-title">
          <h3>📊 RSI指标</h3>
        </div>
        <div id="rsi-gauge" class="chart-dom"></div>
      </div>

      <!-- 成交额面积图 -->
      <div class="chart-item large">
        <div class="chart-title">
          <h3>🌊 成交额趋势</h3>
        </div>
        <div id="area-chart" class="chart-dom"></div>
      </div>

      <!-- 多维度对比图 -->
      <div class="chart-item medium">
        <div class="chart-title">
          <h3>📈 多指标对比</h3>
        </div>
        <div id="multi-line-chart" class="chart-dom"></div>
      </div>

      <!-- 热力图 -->
      <div class="chart-item medium">
        <div class="chart-title">
          <h3>🔥 价格热力图</h3>
        </div>
        <div id="heatmap-chart" class="chart-dom"></div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AdvancedCharts',
  data() {
    return {
      stockCode: '',
      stockName: '',
      updateTime: '',
      klineType: 'candlestick',
      stockData: [],
      charts: {}
    }
  },
  methods: {
    async loadStockData() {
      this.stockCode = this.$route.query.stokcode || this.$route.query.code || '300043'
      this.stockName = this.$route.query.name || '股票数据'
      this.updateTime = new Date().toLocaleString()

      try {
        const url = `http://localhost/com.stoksController!getStocks2?stokcode=${this.stockCode}`
        const response = await this.$axios.get(url)
        this.stockData = response.data || []
        
        // 初始化所有图表
        this.$nextTick(() => {
          this.initAllCharts()
        })
      } catch (error) {
        console.error('数据加载失败:', error)
      }
    },

    initAllCharts() {
      const echarts = require("echarts")
      
      // 初始化所有图表
      this.initKlineChart(echarts)
      this.initVolumeChart(echarts)
      this.initScatterChart(echarts)
      this.initRadarChart(echarts)
      this.initPieChart(echarts)
      this.initGaugeChart(echarts)
      this.initRSIGauge(echarts)
      this.initAreaChart(echarts)
      this.initMultiLineChart(echarts)
      this.initHeatmapChart(echarts)
    },

    // K线图
    initKlineChart(echarts) {
      const chart = echarts.init(document.getElementById('kline-chart'))
      this.charts.kline = chart

      const dates = this.stockData.map(item => item.yyyymmdd)
      
      // 根据图表类型选择不同的数据格式
      let seriesData, seriesConfig
      
      if (this.klineType === 'line') {
        // 折线图：只需要收盘价数据
        seriesData = this.stockData.map(item => parseFloat(item.closeprice))
        seriesConfig = {
          type: 'line',
          data: seriesData,
          smooth: true,
          symbol: 'circle',
          symbolSize: 4,
          lineStyle: {
            color: '#26C6DA',
            width: 3
          },
          itemStyle: {
            color: '#26C6DA'
          },
          areaStyle: {
            color: {
              type: 'linear',
              x: 0, y: 0, x2: 0, y2: 1,
              colorStops: [
                { offset: 0, color: 'rgba(38,198,218,0.3)' },
                { offset: 1, color: 'rgba(38,198,218,0.1)' }
              ]
            }
          }
        }
      } else {
        // 蜡烛图：需要四个价格数据
        seriesData = this.stockData.map(item => [
          parseFloat(item.openprice), parseFloat(item.closeprice), 
          parseFloat(item.lowprice), parseFloat(item.hiprice)
        ])
        seriesConfig = {
          type: 'candlestick',
          data: seriesData,
          itemStyle: {
            color: '#26C6DA',
            color0: '#EF5350',
            borderColor: '#26C6DA',
            borderColor0: '#EF5350'
          }
        }
      }

      const option = {
        backgroundColor: '#ffffff',
        title: {
          text: `${this.stockName} 股价走势 - ${this.klineType === 'line' ? '折线图' : 'K线图'}`,
          left: 'center',
          textStyle: { color: '#333', fontSize: 16 }
        },
        tooltip: {
          trigger: 'axis',
          backgroundColor: 'rgba(50,50,50,0.9)',
          borderColor: '#333',
          textStyle: { color: '#fff' },
          formatter: this.klineType === 'line' ? 
            function(params) {
              return `${params[0].axisValue}<br/>收盘价: ${params[0].data}`
            } :
            function(params) {
              const data = params[0].data;
              return `${params[0].axisValue}<br/>
                      开盘: ${data[0]}<br/>
                      收盘: ${data[1]}<br/>
                      最低: ${data[2]}<br/>
                      最高: ${data[3]}`
            }
        },
        grid: { left: 60, right: 60, top: 60, bottom: 60 },
        xAxis: {
          type: 'category',
          data: dates,
          axisLine: { lineStyle: { color: '#666' } }
        },
        yAxis: {
          type: 'value',
          axisLine: { lineStyle: { color: '#666' } }
        },
        series: [seriesConfig]
      }

      chart.setOption(option)
    },

    // 成交量柱状图
    initVolumeChart(echarts) {
      const chart = echarts.init(document.getElementById('volume-chart'))
      this.charts.volume = chart

      const dates = this.stockData.slice(-20).map(item => item.yyyymmdd)
      const volumes = this.stockData.slice(-20).map(item => item.chengjiaoliang)

      const option = {
        backgroundColor: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
        title: {
          text: '成交量',
          textStyle: { color: '#fff', fontSize: 14 }
        },
        tooltip: {
          trigger: 'axis',
          backgroundColor: 'rgba(0,0,0,0.8)',
          textStyle: { color: '#fff' }
        },
        grid: { left: 40, right: 20, top: 40, bottom: 40 },
        xAxis: {
          type: 'category',
          data: dates,
          axisLabel: { color: '#fff', fontSize: 10 }
        },
        yAxis: {
          type: 'value',
          axisLabel: { color: '#fff', fontSize: 10 }
        },
        series: [{
          type: 'bar',
          data: volumes,
          itemStyle: {
            color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
              { offset: 0, color: '#FFF59D' },
              { offset: 1, color: '#FF9800' }
            ])
          }
        }]
      }

      chart.setOption(option)
    },

    // 散点图
    initScatterChart(echarts) {
      const chart = echarts.init(document.getElementById('scatter-chart'))
      this.charts.scatter = chart

      const scatterData = this.stockData.map(item => [
        item.chengjiaoliang, item.closeprice, item.yyyymmdd
      ])

      const option = {
        backgroundColor: '#1e1e1e',
        title: {
          text: '价格 vs 成交量',
          textStyle: { color: '#fff', fontSize: 14 }
        },
        tooltip: {
          formatter: params => `${params.data[2]}<br/>成交量: ${params.data[0]}<br/>收盘价: ${params.data[1]}`
        },
        grid: { left: 50, right: 20, top: 40, bottom: 40 },
        xAxis: {
          name: '成交量',
          nameTextStyle: { color: '#fff' },
          axisLabel: { color: '#fff' }
        },
        yAxis: {
          name: '收盘价',
          nameTextStyle: { color: '#fff' },
          axisLabel: { color: '#fff' }
        },
        series: [{
          type: 'scatter',
          data: scatterData,
          symbolSize: function(data) { return Math.sqrt(data[0]) / 1000 + 5 },
          itemStyle: {
            color: new echarts.graphic.RadialGradient(0.5, 0.5, 0.5, [
              { offset: 0, color: '#00E676' },
              { offset: 1, color: '#1B5E20' }
            ])
          }
        }]
      }

      chart.setOption(option)
    },

    // 雷达图
    initRadarChart(echarts) {
      const chart = echarts.init(document.getElementById('radar-chart'))
      this.charts.radar = chart

      const latestData = this.stockData[this.stockData.length - 1] || {}
      
      const option = {
        backgroundColor: 'radial-gradient(circle, #1a1a2e, #16213e)',
        title: {
          text: '技术指标',
          textStyle: { color: '#fff', fontSize: 14 }
        },
        radar: {
          indicator: [
            { name: '价格强度', max: 100 },
            { name: '成交活跃', max: 100 },
            { name: '趋势强度', max: 100 },
            { name: '波动性', max: 100 },
            { name: '相对强弱', max: 100 }
          ],
          shape: 'circle',
          axisName: { color: '#fff' },
          splitLine: { lineStyle: { color: 'rgba(255,255,255,0.2)' } },
          axisLine: { lineStyle: { color: 'rgba(255,255,255,0.2)' } }
        },
        series: [{
          type: 'radar',
          data: [{
            value: [75, 60, 85, 70, 80],
            name: '综合评分',
            itemStyle: { color: '#00E676' },
            areaStyle: { color: 'rgba(0,230,118,0.3)' }
          }]
        }]
      }

      chart.setOption(option)
    },

    // 饼图
    initPieChart(echarts) {
      const chart = echarts.init(document.getElementById('pie-chart'))
      this.charts.pie = chart

      // 计算价格区间分布
      const priceRanges = this.calculatePriceDistribution()

      const option = {
        backgroundColor: 'linear-gradient(45deg, #FF6B6B, #4ECDC4)',
        title: {
          text: '价格分布',
          left: 'center',
          textStyle: { color: '#fff', fontSize: 14 }
        },
        tooltip: {
          formatter: '{b}: {c}天 ({d}%)'
        },
        series: [{
          type: 'pie',
          radius: ['30%', '70%'],
          center: ['50%', '60%'],
          data: priceRanges,
          emphasis: {
            itemStyle: {
              shadowBlur: 10,
              shadowOffsetX: 0,
              shadowColor: 'rgba(0, 0, 0, 0.5)'
            }
          },
          labelLine: { lineStyle: { color: '#fff' } },
          label: { color: '#fff' }
        }]
      }

      chart.setOption(option)
    },

    // 仪表盘 - 涨跌幅
    initGaugeChart(echarts) {
      const chart = echarts.init(document.getElementById('gauge-chart'))
      this.charts.gauge = chart

      const changePercent = this.calculateChangePercent()

      const option = {
        backgroundColor: '#2c2c54',
        series: [{
          type: 'gauge',
          startAngle: 180,
          endAngle: 0,
          min: -10,
          max: 10,
          splitNumber: 4,
          axisLine: {
            lineStyle: {
              color: [
                [0.2, '#FF6B6B'],
                [0.8, '#4ECDC4'],
                [1, '#45B7D1']
              ],
              width: 8
            }
          },
          pointer: { length: '60%' },
          detail: {
            valueAnimation: true,
            formatter: '{value}%',
            color: '#fff',
            fontSize: 20
          },
          data: [{ value: changePercent, name: '涨跌幅' }]
        }]
      }

      chart.setOption(option)
    },

    // RSI仪表盘
    initRSIGauge(echarts) {
      const chart = echarts.init(document.getElementById('rsi-gauge'))
      this.charts.rsiGauge = chart

      const rsiValue = Math.random() * 100 // 模拟RSI值

      const option = {
        backgroundColor: '#0f3460',
        series: [{
          type: 'gauge',
          radius: '90%',
          min: 0,
          max: 100,
          axisLine: {
            lineStyle: {
              color: [
                [0.3, '#FF4757'],
                [0.7, '#FFA726'],
                [1, '#66BB6A']
              ],
              width: 10
            }
          },
          detail: {
            valueAnimation: true,
            formatter: '{value}',
            color: '#fff',
            fontSize: 16
          },
          data: [{ value: rsiValue.toFixed(1), name: 'RSI' }]
        }]
      }

      chart.setOption(option)
    },

    // 面积图
    initAreaChart(echarts) {
      const chart = echarts.init(document.getElementById('area-chart'))
      this.charts.area = chart

      const dates = this.stockData.map(item => item.yyyymmdd)
      const amounts = this.stockData.map(item => item.chengjiaoe || 0)

      const option = {
        backgroundColor: 'linear-gradient(180deg, #667eea 0%, #764ba2 100%)',
        title: {
          text: '成交额趋势',
          textStyle: { color: '#fff', fontSize: 16 }
        },
        tooltip: { trigger: 'axis' },
        grid: { left: 60, right: 30, top: 60, bottom: 40 },
        xAxis: {
          type: 'category',
          data: dates,
          axisLabel: { color: '#fff' }
        },
        yAxis: {
          type: 'value',
          axisLabel: { color: '#fff' }
        },
        series: [{
          type: 'line',
          data: amounts,
          smooth: true,
          areaStyle: {
            color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
              { offset: 0, color: 'rgba(255,255,255,0.3)' },
              { offset: 1, color: 'rgba(255,255,255,0.1)' }
            ])
          },
          lineStyle: { color: '#fff', width: 2 }
        }]
      }

      chart.setOption(option)
    },

    // 多线图
    initMultiLineChart(echarts) {
      const chart = echarts.init(document.getElementById('multi-line-chart'))
      this.charts.multiLine = chart

      const dates = this.stockData.slice(-30).map(item => item.yyyymmdd)
      const openPrices = this.stockData.slice(-30).map(item => item.openprice)
      const closePrices = this.stockData.slice(-30).map(item => item.closeprice)
      const highPrices = this.stockData.slice(-30).map(item => item.hiprice)
      const lowPrices = this.stockData.slice(-30).map(item => item.lowprice)

      const option = {
        backgroundColor: '#1a1a1a',
        title: {
          text: '四价对比',
          textStyle: { color: '#fff', fontSize: 14 }
        },
        tooltip: { trigger: 'axis' },
        legend: {
          data: ['开盘', '收盘', '最高', '最低'],
          textStyle: { color: '#fff' }
        },
        grid: { left: 50, right: 30, top: 50, bottom: 30 },
        xAxis: {
          type: 'category',
          data: dates,
          axisLabel: { color: '#666', fontSize: 10 }
        },
        yAxis: {
          type: 'value',
          axisLabel: { color: '#666' }
        },
        series: [
          {
            name: '开盘',
            type: 'line',
            data: openPrices,
            smooth: true,
            lineStyle: { color: '#FF6B6B' }
          },
          {
            name: '收盘',
            type: 'line',
            data: closePrices,
            smooth: true,
            lineStyle: { color: '#4ECDC4' }
          },
          {
            name: '最高',
            type: 'line',
            data: highPrices,
            smooth: true,
            lineStyle: { color: '#45B7D1' }
          },
          {
            name: '最低',
            type: 'line',
            data: lowPrices,
            smooth: true,
            lineStyle: { color: '#96CEB4' }
          }
        ]
      }

      chart.setOption(option)
    },

    // 热力图
    initHeatmapChart(echarts) {
      const chart = echarts.init(document.getElementById('heatmap-chart'))
      this.charts.heatmap = chart

      // 生成热力图数据
      const heatmapData = this.generateHeatmapData()

      const option = {
        backgroundColor: '#404a59',
        title: {
          text: '交易热力图',
          textStyle: { color: '#fff', fontSize: 14 }
        },
        tooltip: {
          formatter: function(params) {
            return `时间: ${params.data[0]}:00<br/>价格区间: ${params.data[1]}<br/>交易强度: ${params.data[2]}`
          }
        },
        grid: { left: 50, right: 20, top: 40, bottom: 40 },
        xAxis: {
          type: 'category',
          data: ['9', '10', '11', '12', '13', '14', '15'],
          axisLabel: { color: '#fff' }
        },
        yAxis: {
          type: 'category',
          data: ['低价区', '中低区', '中价区', '中高区', '高价区'],
          axisLabel: { color: '#fff' }
        },
        visualMap: {
          min: 0,
          max: 100,
          inRange: { color: ['#313695', '#4575b4', '#74add1', '#abd9e9', '#e0f3f8', '#fee090', '#fdae61', '#f46d43', '#d73027', '#a50026'] },
          textStyle: { color: '#fff' }
        },
        series: [{
          type: 'heatmap',
          data: heatmapData,
          emphasis: {
            itemStyle: { shadowBlur: 10, shadowColor: 'rgba(0, 0, 0, 0.5)' }
          }
        }]
      }

      chart.setOption(option)
    },

    switchKlineType(type) {
      this.klineType = type
      this.initKlineChart(require("echarts"))
    },

    calculateChangePercent() {
      if (this.stockData.length < 2) return 0
      const latest = this.stockData[this.stockData.length - 1]
      const previous = this.stockData[this.stockData.length - 2]
      return ((latest.closeprice - previous.closeprice) / previous.closeprice * 100).toFixed(2)
    },

    calculatePriceDistribution() {
      const ranges = { '低价区': 0, '中低价区': 0, '中价区': 0, '中高价区': 0, '高价区': 0 }
      const prices = this.stockData.map(item => item.closeprice).sort((a, b) => a - b)
      const max = Math.max(...prices)
      const min = Math.min(...prices)
      const step = (max - min) / 5

      prices.forEach(price => {
        if (price <= min + step) ranges['低价区']++
        else if (price <= min + step * 2) ranges['中低价区']++
        else if (price <= min + step * 3) ranges['中价区']++
        else if (price <= min + step * 4) ranges['中高价区']++
        else ranges['高价区']++
      })

      return Object.keys(ranges).map(name => ({ name, value: ranges[name] }))
    },

    generateHeatmapData() {
      const data = []
      for (let i = 0; i < 7; i++) {
        for (let j = 0; j < 5; j++) {
          data.push([i, j, Math.floor(Math.random() * 100)])
        }
      }
      return data
    }
  },

  mounted() {
    this.loadStockData()
    
    // 响应式处理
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
.charts-container {
  min-height: 100vh;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  padding: 20px;
}

.charts-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 30px;
  border-radius: 15px;
  margin-bottom: 30px;
  text-align: center;
}

.charts-header h1 {
  margin: 0 0 15px 0;
  font-size: 2rem;
}

.stock-info {
  display: flex;
  justify-content: center;
  gap: 30px;
  font-size: 1.1rem;
}

.stock-code {
  background: rgba(255,255,255,0.2);
  padding: 5px 15px;
  border-radius: 20px;
  font-weight: bold;
}

.charts-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: 20px;
  grid-auto-rows: minmax(300px, auto);
}

.chart-item {
  background: white;
  border-radius: 15px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
  padding: 20px;
  transition: all 0.3s ease;
}

.chart-item:hover {
  transform: translateY(-5px);
  box-shadow: 0 20px 40px rgba(0,0,0,0.15);
}

.chart-item.large {
  grid-column: span 2;
  min-height: 400px;
}

.chart-item.medium {
  min-height: 350px;
}

.chart-item.small {
  min-height: 250px;
}

.chart-title {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
  padding-bottom: 10px;
  border-bottom: 2px solid #f0f0f0;
}

.chart-title h3 {
  margin: 0;
  color: #333;
  font-size: 1.2rem;
}

.chart-controls {
  display: flex;
  gap: 10px;
}

.chart-controls button {
  padding: 5px 12px;
  border: 1px solid #ddd;
  border-radius: 15px;
  background: white;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 0.9rem;
}

.chart-controls button.active,
.chart-controls button:hover {
  background: #667eea;
  color: white;
  border-color: #667eea;
}

.chart-dom {
  width: 100%;
  height: calc(100% - 60px);
  min-height: 200px;
}

@media (max-width: 1200px) {
  .chart-item.large {
    grid-column: span 1;
  }
}

@media (max-width: 768px) {
  .charts-grid {
    grid-template-columns: 1fr;
  }
  
  .charts-header h1 {
    font-size: 1.5rem;
  }
  
  .stock-info {
    flex-direction: column;
    gap: 10px;
  }
}
</style>
