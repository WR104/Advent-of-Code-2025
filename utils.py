from pathlib import Path

def split_sections(lines, separator=""):
    """
    根据空行将数据列表分割成两部分 (例如 Rules 和 Updates)。
    
    Args:
        lines: 包含数据的字符串列表
        separator: 分隔符，默认为空字符串 ""
    
    Returns:
        (part1, part2): 两个列表的元组
    """
    try:
        idx = lines.index(separator)
        return lines[:idx], lines[idx+1:]
    except ValueError:
        print(f"⚠️ Warning: Separator '{separator}' not found in lines.")
        return lines, []

def split_into_blocks(lines, separator=""):
    """
    (进阶版) 如果数据被空行分成了很多块，用这个。
    返回一个列表的列表: [[block1], [block2], [block3]...]
    """
    blocks = []
    current_block = []
    
    for line in lines:
        if line == separator:
            if current_block:
                blocks.append(current_block)
                current_block = []
        else:
            current_block.append(line)
            
    if current_block:
        blocks.append(current_block)
        
    return blocks