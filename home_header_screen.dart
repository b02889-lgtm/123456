import 'package:flutter/material.dart';

class HomeHeaderScreen extends StatefulWidget {
  const HomeHeaderScreen({Key? key}) : super(key: key);

  @override
  State<HomeHeaderScreen> createState() => _HomeHeaderScreenState();
}

class _HomeHeaderScreenState extends State<HomeHeaderScreen> {
  bool _showAnalysisPanel = false;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('Home Header Demo'),
      ),
      body: Stack(
        children: [
          // 主要内容区域
          Container(
            width: double.infinity,
            height: double.infinity,
            color: Colors.grey[200],
            child: Center(
              child: Text('Main Content Area'),
            ),
          ),
          
          // 使用 PositionedDirectional 定位标题文字
          PositionedDirectional(
            bottom: 94,
            start: 16,
            end: 16, // 这里限制了整个区域的度
            child: SizedBox(
              height: 52,
              child: Row(
                children: <Widget>[
                  Expanded(  // 使用了 Expanded，但是...
                    child: Text(
                      HomeAppBar.getAppTitle(context, isChinaLocal),
                      style: IotThemeOptions.of(context).h1.copyWith(
                        color: Colors.white,
                        fontWeight: FontWeight.bold,
                      ),
                      maxLines: 1,
                      overflow: TextOverflow.ellipsis,
                    ),
                  ),
                  // 可以在这里添加更多的小部件
                  IconButton(
                    icon: Icon(Icons.settings, color: Colors.white),
                    onPressed: () {
                      // 设置按钮动作
                    },
                  ),
                ],
              ),
            ),
          ),
          
          // 添加一个浮动按钮来显示/隐藏分析面板
          Positioned(
            top: 16,
            right: 16,
            child: FloatingActionButton(
              mini: true,
              onPressed: () {
                setState(() {
                  _showAnalysisPanel = !_showAnalysisPanel;
                });
              },
              child: Icon(_showAnalysisPanel ? Icons.close : Icons.analytics),
              tooltip: '问题分析',
            ),
          ),
          
          // 可滚动的问题分析面板
          if (_showAnalysisPanel)
            Positioned(
              top: 80,
              left: 16,
              right: 16,
              bottom: 180,
              child: Container(
                decoration: BoxDecoration(
                  color: Colors.grey[900]?.withOpacity(0.95),
                  borderRadius: BorderRadius.circular(12),
                  border: Border.all(
                    color: Colors.red,
                    width: 3,
                  ),
                  boxShadow: [
                    BoxShadow(
                      color: Colors.black.withOpacity(0.5),
                      blurRadius: 10,
                      offset: Offset(0, 5),
                    ),
                  ],
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    // 标题栏
                    Container(
                      padding: EdgeInsets.all(16),
                      decoration: BoxDecoration(
                        border: Border(
                          bottom: BorderSide(
                            color: Colors.grey[700]!,
                            width: 1,
                          ),
                        ),
                      ),
                      child: Row(
                        children: [
                          Icon(Icons.analytics, color: Colors.white, size: 20),
                          SizedBox(width: 8),
                          Text(
                            '问题分析',
                            style: TextStyle(
                              color: Colors.white,
                              fontSize: 18,
                              fontWeight: FontWeight.bold,
                            ),
                          ),
                        ],
                      ),
                    ),
                    
                    // 可滚动的内容区域
                    Expanded(
                      child: SingleChildScrollView(
                        padding: EdgeInsets.all(16),
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            // 文件引用
                            RichText(
                              text: TextSpan(
                                style: TextStyle(
                                  color: Colors.grey[400],
                                  fontSize: 14,
                                ),
                                children: [
                                  TextSpan(text: '在 '),
                                  TextSpan(
                                    text: 'home_header_screen.dart:164-186',
                                    style: TextStyle(
                                      color: Colors.blue[300],
                                      decoration: TextDecoration.underline,
                                    ),
                                  ),
                                  TextSpan(text: ' 中，标题文字的布局存在以下问题：'),
                                ],
                              ),
                            ),
                            
                            SizedBox(height: 16),
                            
                            // 代码块
                            Container(
                              padding: EdgeInsets.all(12),
                              decoration: BoxDecoration(
                                color: Colors.black.withOpacity(0.5),
                                borderRadius: BorderRadius.circular(8),
                              ),
                              child: Column(
                                crossAxisAlignment: CrossAxisAlignment.start,
                                children: [
                                  _buildCodeLine('bottom: 94,', indent: 0),
                                  _buildCodeLine('start: 16,', indent: 0),
                                  _buildCodeLine('end: 16,     // ⚠️ 这里限制了整个区域的宽度', indent: 0, hasWarning: true),
                                  _buildCodeLine('child: SizedBox(', indent: 0),
                                  _buildCodeLine('height: 52,', indent: 1),
                                  _buildCodeLine('child: Row(', indent: 1),
                                  _buildCodeLine('children: <Widget>[', indent: 2),
                                  _buildCodeLine('Expanded(  // ✅ 使用了 Expanded，但是...', indent: 3, hasSuccess: true),
                                  _buildCodeLine('child: Text(', indent: 4),
                                ],
                              ),
                            ),
                            
                            SizedBox(height: 16),
                            
                            // 代码说明
                            Container(
                              padding: EdgeInsets.all(12),
                              decoration: BoxDecoration(
                                color: Colors.black.withOpacity(0.5),
                                borderRadius: BorderRadius.circular(8),
                              ),
                              child: Column(
                                crossAxisAlignment: CrossAxisAlignment.start,
                                children: [
                                  _buildCodeLine('HomeAppBar.getAppTitle(context, isChinaLocal),', indent: 0),
                                  _buildCodeLine('style:', indent: 1),
                                  _buildCodeLine('IotThemeOptions.of(context).h1.copyWith(', indent: 0),
                                ],
                              ),
                            ),
                            
                            SizedBox(height: 16),
                            
                            // 关键点说明
                            Text(
                              '关键点：',
                              style: TextStyle(
                                color: Colors.white,
                                fontSize: 16,
                                fontWeight: FontWeight.bold,
                              ),
                            ),
                            SizedBox(height: 8),
                            _buildBulletPoint('PositionedDirectional 使用 bottom: 94 从底部定位'),
                            _buildBulletPoint('start: 16 和 end: 16 限制了左右边距'),
                            _buildBulletPoint('SizedBox 的 height: 52 固定了容器高度'),
                            _buildBulletPoint('Row 中使用了 Expanded 组件让文本占据可用空间'),
                            _buildBulletPoint('Text 组件支持文本溢出处理'),
                            
                            SizedBox(height: 16),
                            
                            // 布局结构
                            Text(
                              '布局结构：',
                              style: TextStyle(
                                color: Colors.white,
                                fontSize: 16,
                                fontWeight: FontWeight.bold,
                              ),
                            ),
                            SizedBox(height: 8),
                            _buildTreeItem('Stack（堆栈布局）', 0),
                            _buildTreeItem('Container（主内容区域）', 1),
                            _buildTreeItem('PositionedDirectional（定位的标题区域）', 1),
                            _buildTreeItem('SizedBox（固定高度容器）', 2),
                            _buildTreeItem('Row（水平布局）', 3),
                            _buildTreeItem('Expanded（可扩展空间）', 4),
                            _buildTreeItem('Text（标题文字）', 5),
                            _buildTreeItem('IconButton（设置按钮）', 4),
                            
                            SizedBox(height: 24),
                          ],
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            ),
        ],
      ),
    );
  }
  
  // 构建代码行
  Widget _buildCodeLine(String code, {int indent = 0, bool hasWarning = false, bool hasSuccess = false}) {
    return Padding(
      padding: EdgeInsets.only(left: indent * 16.0, top: 2, bottom: 2),
      child: Text(
        code,
        style: TextStyle(
          color: hasWarning ? Colors.orange[300] :
                 hasSuccess ? Colors.green[300] : Colors.grey[300],
          fontSize: 13,
          fontFamily: 'Courier',
        ),
      ),
    );
  }
  
  // 构建要点列表项
  Widget _buildBulletPoint(String text) {
    return Padding(
      padding: EdgeInsets.only(left: 8, top: 4, bottom: 4),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            '• ',
            style: TextStyle(color: Colors.blue[300], fontSize: 14),
          ),
          Expanded(
            child: Text(
              text,
              style: TextStyle(
                color: Colors.grey[300],
                fontSize: 14,
              ),
            ),
          ),
        ],
      ),
    );
  }
  
  // 构建树形结构项
  Widget _buildTreeItem(String text, int level) {
    return Padding(
      padding: EdgeInsets.only(left: level * 16.0, top: 2, bottom: 2),
      child: Row(
        children: [
          if (level > 0) ...[
            Text(
              '└─ ',
              style: TextStyle(color: Colors.grey[600], fontSize: 14),
            ),
          ],
          Text(
            text,
            style: TextStyle(
              color: Colors.cyan[300],
              fontSize: 14,
            ),
          ),
        ],
      ),
    );
  }
}

// HomeAppBar 辅助类
class HomeAppBar {
  static String getAppTitle(BuildContext context, bool isChinaLocal) {
    return isChinaLocal ? '智能家居' : 'Smart Home';
  }
}

// IotThemeOptions 主题选项类
class IotThemeOptions {
  final TextStyle h1;
  final TextStyle h2;
  final TextStyle body;

  const IotThemeOptions({
    required this.h1,
    required this.h2,
    required this.body,
  });

  static IotThemeOptions of(BuildContext context) {
    return IotThemeOptions(
      h1: TextStyle(
        fontSize: 24,
        fontWeight: FontWeight.w600,
        color: Colors.black87,
      ),
      h2: TextStyle(
        fontSize: 20,
        fontWeight: FontWeight.w500,
        color: Colors.black87,
      ),
      body: TextStyle(
        fontSize: 16,
        fontWeight: FontWeight.normal,
        color: Colors.black87,
      ),
    );
  }
}

// 使用示例
void main() {
  runApp(
    MaterialApp(
      title: 'Flutter PositionedDirectional Demo',
      theme: ThemeData(
        primarySwatch: Colors.blue,
        visualDensity: VisualDensity.adaptivePlatformDensity,
      ),
      home: HomeHeaderScreen(),
    ),
  );
}