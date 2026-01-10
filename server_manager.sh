#!/bin/bash

# MUN Hunter 服务器管理脚本
# 用于启动、停止、重启和查看服务器状态

# 配置
PROJECT_DIR="/Users/wulinxuan/Documents/trae_projects/F"
SERVER_SCRIPT="app_advanced.py"
LOG_FILE="$PROJECT_DIR/server.log"
PID_FILE="$PROJECT_DIR/server.pid"

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 函数：检查服务器是否运行
check_server() {
    if [ -f "$PID_FILE" ]; then
        PID=$(cat "$PID_FILE")
        if ps -p $PID > /dev/null 2>&1; then
            return 0
        else
            rm -f "$PID_FILE"
            return 1
        fi
    else
        return 1
    fi
}

# 函数：启动服务器
start_server() {
    if check_server; then
        echo -e "${YELLOW}服务器已在运行中 (PID: $(cat $PID_FILE))${NC}"
        return 1
    fi
    
    echo -e "${BLUE}正在启动 MUN Hunter 服务器...${NC}"
    
    cd "$PROJECT_DIR"
    
    # 使用nohup在后台启动
    nohup python3 "$SERVER_SCRIPT" > "$LOG_FILE" 2>&1 &
    echo $! > "$PID_FILE"
    
    # 等待服务器启动
    sleep 3
    
    # 检查服务器是否成功启动
    if check_server; then
        echo -e "${GREEN}✓ 服务器启动成功！${NC}"
        echo -e "${GREEN}  访问地址: http://127.0.0.1:5001${NC}"
        echo -e "${GREEN}  日志文件: $LOG_FILE${NC}"
        echo -e "${GREEN}  进程ID: $(cat $PID_FILE)${NC}"
        echo ""
        echo -e "${BLUE}查看实时日志:${NC}"
        echo "  tail -f $LOG_FILE"
        echo ""
        echo -e "${BLUE}停止服务器:${NC}"
        echo "  ./server_manager.sh stop"
        echo ""
        echo -e "${BLUE}重启服务器:${NC}"
        echo "  ./server_manager.sh restart"
    else
        echo -e "${RED}✗ 服务器启动失败！${NC}"
        echo -e "${RED}  请查看日志文件: $LOG_FILE${NC}"
        return 1
    fi
}

# 函数：停止服务器
stop_server() {
    if ! check_server; then
        echo -e "${YELLOW}服务器未运行${NC}"
        return 1
    fi
    
    echo -e "${BLUE}正在停止 MUN Hunter 服务器...${NC}"
    
    PID=$(cat "$PID_FILE")
    kill $PID 2>/dev/null
    
    # 等待进程结束
    for i in {1..10}; do
        if ! ps -p $PID > /dev/null 2>&1; then
            break
        fi
        sleep 1
    done
    
    # 强制杀死进程（如果仍在运行）
    if ps -p $PID > /dev/null 2>&1; then
        kill -9 $PID 2>/dev/null
    fi
    
    rm -f "$PID_FILE"
    
    echo -e "${GREEN}✓ 服务器已停止${NC}"
}

# 函数：重启服务器
restart_server() {
    echo -e "${BLUE}正在重启 MUN Hunter 服务器...${NC}"
    stop_server
    sleep 2
    start_server
}

# 函数：查看服务器状态
status_server() {
    if check_server; then
        PID=$(cat "$PID_FILE")
        echo -e "${GREEN}✓ 服务器正在运行${NC}"
        echo -e "${GREEN}  进程ID: $PID${NC}"
        echo -e "${GREEN}  访问地址: http://127.0.0.1:5001${NC}"
        echo -e "${GREEN}  日志文件: $LOG_FILE${NC}"
        echo ""
        echo -e "${BLUE}查看实时日志:${NC}"
        echo "  tail -f $LOG_FILE"
    else
        echo -e "${RED}✗ 服务器未运行${NC}"
        echo ""
        echo -e "${BLUE}启动服务器:${NC}"
        echo "  ./server_manager.sh start"
    fi
}

# 函数：查看日志
view_logs() {
    if [ -f "$LOG_FILE" ]; then
        echo -e "${BLUE}查看服务器日志 (Ctrl+C 退出):${NC}"
        echo ""
        tail -f "$LOG_FILE"
    else
        echo -e "${RED}✗ 日志文件不存在: $LOG_FILE${NC}"
    fi
}

# 函数：清理日志
clean_logs() {
    if [ -f "$LOG_FILE" ]; then
        echo -e "${BLUE}正在清理日志文件...${NC}"
        > "$LOG_FILE"
        echo -e "${GREEN}✓ 日志文件已清理${NC}"
    else
        echo -e "${YELLOW}日志文件不存在${NC}"
    fi
}

# 函数：显示帮助信息
show_help() {
    echo "MUN Hunter 服务器管理脚本"
    echo ""
    echo "用法: ./server_manager.sh [命令]"
    echo ""
    echo "命令:"
    echo "  start     启动服务器"
    echo "  stop      停止服务器"
    echo "  restart   重启服务器"
    echo "  status    查看服务器状态"
    echo "  logs      查看实时日志"
    echo "  clean     清理日志文件"
    echo "  help      显示帮助信息"
    echo ""
    echo "示例:"
    echo "  ./server_manager.sh start"
    echo "  ./server_manager.sh stop"
    echo "  ./server_manager.sh restart"
    echo "  ./server_manager.sh status"
    echo "  ./server_manager.sh logs"
}

# 主程序
case "$1" in
    start)
        start_server
        ;;
    stop)
        stop_server
        ;;
    restart)
        restart_server
        ;;
    status)
        status_server
        ;;
    logs)
        view_logs
        ;;
    clean)
        clean_logs
        ;;
    help|--help|-h)
        show_help
        ;;
    *)
        echo -e "${RED}错误: 未知命令 '$1'${NC}"
        echo ""
        show_help
        exit 1
        ;;
esac