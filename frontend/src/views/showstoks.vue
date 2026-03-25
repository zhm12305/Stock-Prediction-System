<template>
	<div class="stock-analysis-container">
		<!-- 页面头部信息 -->
		<div class="stock-header">
			<h1>📈 {{stockName || '股票数据分析'}}</h1>
			<div class="stock-meta">
				<span class="stock-code">{{stockCode}}</span>
				<button @click="goToAdvancedCharts" class="advanced-btn">🚀 查看高级分析</button>
			</div>
		</div>

		<!-- K线图容器 -->
		<div class="chart-section">
			<div class="chart-controls">
				<h2>📊 K线图分析</h2>
				<div class="control-buttons">
					<button @click="switchPeriod('day')" :class="{'active': period === 'day'}">日线</button>
					<button @click="switchPeriod('week')" :class="{'active': period === 'week'}">周线</button>
					<button @click="refreshData" class="refresh-btn">🔄 刷新</button>
				</div>
			</div>
			<div id="main" class="main-chart"></div>
		</div>

		<!-- 数据统计卡片 -->
		<div class="stats-cards">
			<div class="stat-card">
				<div class="stat-icon">📊</div>
				<div class="stat-content">
					<h3>最新价格</h3>
					<p class="stat-value">{{latestPrice}}</p>
				</div>
			</div>
			<div class="stat-card">
				<div class="stat-icon">📈</div>
				<div class="stat-content">
					<h3>涨跌幅</h3>
					<p class="stat-value" :class="changeClass">{{changePercent}}%</p>
				</div>
			</div>
			<div class="stat-card">
				<div class="stat-icon">💰</div>
				<div class="stat-content">
					<h3>成交量</h3>
					<p class="stat-value">{{latestVolume}}</p>
				</div>
			</div>
			<div class="stat-card">
				<div class="stat-icon">🎯</div>
				<div class="stat-content">
					<h3>振幅</h3>
					<p class="stat-value">{{amplitude}}%</p>
				</div>
			</div>
		</div>
	</div>
</template>

<script>
import routerSupport from '@/router/routerSupport'

export default{
	data(){
		return {
			stockCode: '',
			stockName: '',
			period: 'day',
			stockData: [],
			latestPrice: 0,
			changePercent: 0,
			latestVolume: 0,
			amplitude: 0,
			option: {
				backgroundColor: '#ffffff',
				title: {
					text: '股价走势分析',
					left: 'center',
					textStyle: {
						color: '#333',
						fontSize: 18,
						fontWeight: 'bold'
					}
				},
				tooltip: {
					trigger: 'axis',
					backgroundColor: 'rgba(50,50,50,0.9)',
					borderColor: '#333',
					borderWidth: 1,
					textStyle: { color: '#fff' },
					formatter: function(params) {
						const data = params[0].data;
						return `日期: ${params[0].axisValue}<br/>
								开盘: ${data[0]}<br/>
								收盘: ${data[1]}<br/>
								最低: ${data[2]}<br/>
								最高: ${data[3]}`;
					}
				},
				legend: {
					data: ['K线'],
					top: '30px'
				},
				grid: {
					left: '3%',
					right: '4%',
					bottom: '3%',
					containLabel: true,
					borderColor: '#f0f0f0'
				},
				xAxis: {
					type: 'category',
					data: [],
					boundaryGap: true,
					axisLine: {
						lineStyle: { color: '#666' }
					},
					axisTick: { show: false },
					axisLabel: {
						color: '#666',
						formatter: function(value) {
							return value.substr(4); // 只显示月日
						}
					}
				},
				yAxis: {
					type: 'value',
					scale: true,
					axisLine: { 
						show: false 
					},
					axisTick: { show: false },
					axisLabel: { 
						color: '#666' 
					},
					splitLine: {
						lineStyle: { 
							color: '#f0f0f0',
							type: 'dashed'
						}
					}
				},
				series: [{
					name: 'K线',
					type: 'candlestick',
					data: [],
					itemStyle: {
						color: '#26C6DA',      // 阳线颜色 
						color0: '#EF5350',     // 阴线颜色
						borderColor: '#26C6DA', // 阳线边框
						borderColor0: '#EF5350' // 阴线边框
					},
					emphasis: {
						itemStyle: {
							shadowBlur: 10,
							shadowColor: 'rgba(0, 0, 0, 0.3)'
						}
					}
				}]
			}
		}
	},
	methods: {
		loadStockData() {
			this.stockCode = this.$route.query.stokcode || ''
			this.stockName = this.$route.query.name || this.stockCode
			
			document.title = `${this.stockName} - 股票分析`
			
			let url = "http://localhost/com.stoksController!getStocks2?stokcode="+this.stockCode
			this.$axios.get(url)
			.then(response => {
				let jsonarr = response.data || []
				this.stockData = jsonarr
				
				let x0_date = []
				let klines_data = []
				
				jsonarr.forEach(item => {
					x0_date.push(item.yyyymmdd)
					klines_data.push([
						item.openprice,
						item.closeprice, 
						item.lowprice,
						item.hiprice
					])
				})
				
				this.option.xAxis.data = x0_date
				this.option.series[0].data = klines_data
				this.option.title.text = `${this.stockName} 股价走势`
				
				// 计算统计数据
				this.calculateStats(jsonarr)
				
				// 更新图表
				this.updateChart()
			})
			.catch(error => {
				console.error('数据加载失败:', error)
			})
		},
		
		calculateStats(data) {
			if (data.length === 0) return
			
			const latest = data[data.length - 1]
			const previous = data.length > 1 ? data[data.length - 2] : latest
			
			this.latestPrice = latest.closeprice
			this.changePercent = ((latest.closeprice - previous.closeprice) / previous.closeprice * 100).toFixed(2)
			this.latestVolume = this.formatNumber(latest.chengjiaoliang)
			this.amplitude = ((latest.hiprice - latest.lowprice) / previous.closeprice * 100).toFixed(2)
		},
		
		updateChart() {
			let echarts = require("echarts")
			let myChart = echarts.init(document.getElementById('main'))
			myChart.setOption(this.option)
			
			// 响应式处理
			window.addEventListener('resize', () => myChart.resize())
		},
		
		switchPeriod(period) {
			this.period = period
			// 这里可以根据周期重新加载数据
			this.loadStockData()
		},
		
		refreshData() {
			this.loadStockData()
		},
		
		goToAdvancedCharts() {
			routerSupport.call(this, 'AdvancedCharts.vue', {
				stokcode: this.stockCode,
				name: this.stockName
			}, `高级分析 - ${this.stockName}`)
		},
		
		formatNumber(num) {
			if (num >= 10000) {
				return (num / 10000).toFixed(1) + '万'
			}
			return num.toString()
		}
	},
	computed: {
		changeClass() {
			return this.changePercent >= 0 ? 'positive' : 'negative'
		}
	},
	mounted() {
		this.loadStockData()
	}
}
</script>

<style scoped>
.stock-analysis-container {
	padding: 20px;
	background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
	min-height: 100vh;
}

.stock-header {
	background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
	color: white;
	padding: 30px;
	border-radius: 15px;
	margin-bottom: 30px;
	text-align: center;
	box-shadow: 0 10px 30px rgba(0,0,0,0.1);
}

.stock-header h1 {
	margin: 0 0 15px 0;
	font-size: 2.2rem;
	font-weight: bold;
}

.stock-meta {
	display: flex;
	justify-content: center;
	align-items: center;
	gap: 20px;
	flex-wrap: wrap;
}

.stock-code {
	background: rgba(255,255,255,0.2);
	padding: 8px 20px;
	border-radius: 25px;
	font-weight: bold;
	font-size: 1.1rem;
	backdrop-filter: blur(10px);
}

.advanced-btn {
	background: rgba(255,255,255,0.9);
	color: #667eea;
	border: none;
	padding: 10px 20px;
	border-radius: 25px;
	cursor: pointer;
	font-weight: bold;
	transition: all 0.3s ease;
}

.advanced-btn:hover {
	background: white;
	transform: translateY(-2px);
	box-shadow: 0 5px 15px rgba(0,0,0,0.2);
}

.chart-section {
	background: white;
	border-radius: 15px;
	padding: 25px;
	margin-bottom: 30px;
	box-shadow: 0 10px 30px rgba(0,0,0,0.1);
}

.chart-controls {
	display: flex;
	justify-content: space-between;
	align-items: center;
	margin-bottom: 20px;
	padding-bottom: 15px;
	border-bottom: 2px solid #f0f0f0;
}

.chart-controls h2 {
	margin: 0;
	color: #333;
	font-size: 1.5rem;
}

.control-buttons {
	display: flex;
	gap: 10px;
	align-items: center;
}

.control-buttons button {
	padding: 8px 16px;
	border: 1px solid #ddd;
	border-radius: 20px;
	background: white;
	cursor: pointer;
	transition: all 0.3s ease;
	font-size: 0.9rem;
}

.control-buttons button.active,
.control-buttons button:hover {
	background: #667eea;
	color: white;
	border-color: #667eea;
}

.refresh-btn {
	background: #4ECDC4 !important;
	border-color: #4ECDC4 !important;
}

.main-chart {
	width: 100%;
	height: 500px;
	border-radius: 10px;
}

.stats-cards {
	display: grid;
	grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
	gap: 20px;
}

.stat-card {
	background: white;
	border-radius: 15px;
	padding: 25px;
	display: flex;
	align-items: center;
	gap: 20px;
	box-shadow: 0 10px 30px rgba(0,0,0,0.1);
	transition: all 0.3s ease;
}

.stat-card:hover {
	transform: translateY(-5px);
	box-shadow: 0 20px 40px rgba(0,0,0,0.15);
}

.stat-icon {
	font-size: 2.5rem;
	width: 60px;
	height: 60px;
	display: flex;
	align-items: center;
	justify-content: center;
	background: linear-gradient(135deg, #667eea, #764ba2);
	border-radius: 50%;
	color: white;
	box-shadow: 0 5px 15px rgba(102,126,234,0.3);
}

.stat-content h3 {
	margin: 0 0 8px 0;
	color: #666;
	font-size: 0.9rem;
	font-weight: 500;
}

.stat-value {
	margin: 0;
	font-size: 1.8rem;
	font-weight: bold;
	color: #333;
}

.stat-value.positive {
	color: #4CAF50;
}

.stat-value.negative {
	color: #F44336;
}

@media (max-width: 768px) {
	.stock-header h1 {
		font-size: 1.8rem;
	}
	
	.stock-meta {
		flex-direction: column;
		gap: 15px;
	}
	
	.chart-controls {
		flex-direction: column;
		gap: 15px;
		align-items: flex-start;
	}
	
	.main-chart {
		height: 400px;
	}
	
	.stats-cards {
		grid-template-columns: 1fr;
	}
}
</style>
