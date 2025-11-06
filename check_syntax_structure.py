import re

# 读取practice.html文件
with open('practice.html', 'r', encoding='utf-8') as file:
    html_content = file.read()

# 提取第一个script标签的内容
script_match = re.search(r'<script[^>]*>([\s\S]*?)<\/script>', html_content)

if script_match:
    script_content = script_match.group(1)
    
    # 清理代码，移除注释和空白
    # 移除单行注释
    cleaned = re.sub(r'//.*$', '', script_content, flags=re.MULTILINE)
    # 移除多行注释
    cleaned = re.sub(r'\/\*[\s\S]*?\*\/', '', cleaned)
    # 移除多余的空白
    cleaned = ' '.join(cleaned.split())
    
    # 检查嵌套结构
    print('分析JavaScript代码结构...')
    
    # 使用栈来跟踪括号
    brace_stack = []
    paren_stack = []
    bracket_stack = []
    quote_stack = []
    
    # 跟踪最后一个括号的位置
    last_open_brace_pos = -1
    last_close_brace_pos = -1
    
    # 遍历字符
    i = 0
    while i < len(cleaned):
        char = cleaned[i]
        
        # 跳过空格
        if char.isspace():
            i += 1
            continue
        
        # 处理字符串
        if char in ["'", '"', '`'] and (i == 0 or cleaned[i-1] != '\\'):
            if quote_stack and quote_stack[-1] == char:
                quote_stack.pop()
            else:
                quote_stack.append(char)
        
        # 只有在非字符串内部时处理括号
        if not quote_stack:
            if char == '{':
                brace_stack.append(i)
                last_open_brace_pos = i
            elif char == '}':
                if brace_stack:
                    brace_stack.pop()
                else:
                    print(f"发现多余的右大括号在位置 {i}: '{cleaned[max(0, i-20):min(len(cleaned), i+20)]}'")
                last_close_brace_pos = i
            elif char == '(':
                paren_stack.append(i)
            elif char == ')':
                if paren_stack:
                    paren_stack.pop()
                else:
                    print(f"发现多余的右小括号在位置 {i}: '{cleaned[max(0, i-20):min(len(cleaned), i+20)]}'")
            elif char == '[':
                bracket_stack.append(i)
            elif char == ']':
                if bracket_stack:
                    bracket_stack.pop()
                else:
                    print(f"发现多余的右方括号在位置 {i}: '{cleaned[max(0, i-20):min(len(cleaned), i+20)]}'")
        
        i += 1
    
    # 检查未闭合的括号
    if brace_stack:
        print(f"有 {len(brace_stack)} 个未闭合的左大括号")
    if paren_stack:
        print(f"有 {len(paren_stack)} 个未闭合的左小括号")
    if bracket_stack:
        print(f"有 {len(bracket_stack)} 个未闭合的左方括号")
    if quote_stack:
        print(f"有 {len(quote_stack)} 个未闭合的引号")
    
    # 检查代码的最后部分
    print('\n检查script标签结束前的代码...')
    lines = script_content.strip().split('\n')
    last_5_lines = lines[-5:]
    for i, line in enumerate(last_5_lines, len(lines) - 4):
        print(f"第{i}行: {line.strip()}")
    
    # 检查是否有多余的闭合括号模式
    print('\n检查可能的语法错误模式...')
    patterns_to_check = [
        r'\}\s*\}\s*\}\s*$',  # 三个连续的闭合括号在末尾
        r'\);\s*\}\s*\s*$',    # 函数结束后额外的大括号
        r'\}\s*\}\s*$',        # 两个连续的闭合括号在末尾
    ]
    
    for pattern in patterns_to_check:
        if re.search(pattern, script_content.strip()):
            print(f"警告: 匹配到可能的多余括号模式: {pattern}")
    
else:
    print('未找到script标签')