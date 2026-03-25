import Vue from 'vue'
import VueRouter from 'vue-router'

Vue.use(VueRouter)

const routes = [
  // 首页路由
  {
    path: '/',
    name: 'home',
    component: () => import('../views/Home.vue')
  },
  // 首页备用路由
  {
    path: '/Home',
    name: 'Home',
    component: () => import('../views/Home.vue')
  },
  // 股票数据展示
  {
    path: '/showstoks',
    name: 'showstoks', 
    component: () => import('../views/showstoks.vue')
  },
  // 股票预测
  {
    path: '/yuce',
    name: 'yuce',
    component: () => import('../views/yuce.vue')
  },
  // 添加股票菜单
  {
    path: '/addMenu',
    name: 'addMenu',
    component: () => import('../views/addMenu.vue')
  },
  // 数据更新
  {
    path: '/gengxin', 
    name: 'gengxin',
    component: () => import('../views/gengxin.vue')
  },
  // 高级图表分析
  {
    path: '/AdvancedCharts',
    name: 'AdvancedCharts',
    component: () => import('../views/AdvancedCharts.vue')
  },
  // 机器学习模型实验室
  {
    path: '/ModelLab',
    name: 'ModelLab',
    component: () => import('../views/ModelLab.vue')
  },
  // 技术指标分析工作室
  {
    path: '/TechnicalIndicators',
    name: 'TechnicalIndicators',
    component: () => import('../views/TechnicalIndicators.vue')
  },
  // 智能交易信号生成器
  {
    path: '/TradingSignals',
    name: 'TradingSignals',
    component: () => import('../views/TradingSignals.vue')
  },
  // 风险评估分析
  {
    path: '/RiskAnalysis',
    name: 'RiskAnalysis',
    component: () => import('../views/RiskAnalysis.vue')
  },
  // 投资组合优化
  {
    path: '/PortfolioOptimizer',
    name: 'PortfolioOptimizer',
    component: () => import('../views/PortfolioOptimizer.vue')
  },
  // 策略回测中心
  {
    path: '/BacktestCenter',
    name: 'BacktestCenter',
    component: () => import('../views/BacktestCenter.vue')
  },
  // 实时预警系统
  {
    path: '/AlertSystem',
    name: 'AlertSystem',
    component: () => import('../views/AlertSystem.vue')
  },
  // AI分析师
  {
    path: '/AIAnalyst',
    name: 'AIAnalyst',
    component: () => import('../views/AIAnalyst.vue')
  },
  // 市场情绪分析
  {
    path: '/SentimentAnalysis',
    name: 'SentimentAnalysis',
    component: () => import('../views/SentimentAnalysis.vue')
  }
]

const router = new VueRouter({
  mode: 'history',
  base: process.env.BASE_URL,
  routes
})

// 在router/index.js中重写push方法 解决第二次跳转同一页面报错的问题
const originalPush = VueRouter.prototype.push;
VueRouter.prototype.push = function push(location) {
    return originalPush.call(this, location).catch(err => {
        if (err.name !== 'NavigationDuplicated') throw err;
    });
};


export default router
