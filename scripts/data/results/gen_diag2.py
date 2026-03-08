import json

commands = []

commands.append({
    "name": "diagcpu",
    "synopsis": "diagcpu [-c] [-l] [-v]",
    "description": "diagcpu 명령은 시스템 CPU의 진단 테스트를 수행하는 도구입니다. 프로세서의 기능적 무결성을 검증하고 잠재적인 하드웨어 결함을 감지합니다.\n\nCPU 관련 하드웨어 오류가 의심될 때 프로세서의 기본 연산, 캐시, 레지스터 등을 테스트하여 정상 동작 여부를 확인합니다.\n\n정기적인 하드웨어 점검이나 CPU 교체 후 검증 작업에 활용되며, IBM 서비스 요청 시 진단 결과를 제출하는 데 사용됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-c", "description": "모든 CPU에 대해 진단을 실행합니다"},
        {"flag": "-l", "description": "진단 가능한 CPU 목록을 표시합니다"},
        {"flag": "-v", "description": "상세 진단 모드로 실행합니다"},
        {"flag": "-r", "description": "이전 진단 결과를 표시합니다"},
        {"flag": "-t TestID", "description": "특정 테스트만 실행합니다"}
    ],
    "examples": [
        {"title": "전체 CPU 진단 실행", "command": "diagcpu -c", "explanation": "시스템의 모든 CPU에 대해 진단 테스트를 수행합니다"},
        {"title": "CPU 목록 확인", "command": "diagcpu -l", "explanation": "진단 가능한 CPU 장치 목록을 표시합니다"},
        {"title": "상세 모드 진단", "command": "diagcpu -v -c", "explanation": "모든 CPU에 대해 상세 진단 정보를 출력하며 테스트합니다"}
    ],
    "related_commands": ["lsdev", "lscfg", "diagmenu"],
    "common_errors": [
        {"error": "No CPU devices found for diagnostics", "cause": "진단 가능한 CPU 장치가 감지되지 않았습니다", "solution": "lsdev -Cc processor로 CPU 장치 상태를 확인하세요"},
        {"error": "Diagnostics require exclusive access", "cause": "다른 프로세스가 CPU를 독점적으로 사용 중입니다", "solution": "유지보수 모드에서 진단을 실행하세요"}
    ],
    "tips": "CPU 진단은 시스템 부하가 적은 유지보수 시간에 수행하는 것이 좋습니다. 진단 중에는 해당 CPU의 성능이 저하될 수 있습니다.",
    "see_also": ["diag(1)", "lscfg(1)", "prtconf(1)"],
    "danger_level": "caution",
    "requires_root": True
})

commands.append({
    "name": "diagdisk",
    "synopsis": "diagdisk [-d Device] [-l] [-c] [-v]",
    "description": "diagdisk 명령은 디스크 장치의 진단 테스트를 수행하는 도구입니다. 디스크의 읽기/쓰기 기능, 미디어 무결성, 컨트롤러 동작 등을 검증합니다.\n\n디스크 I/O 오류가 발생하거나 디스크 교체 후 정상 동작을 확인할 때 사용합니다. 비파괴 테스트와 파괴 테스트 모드를 모두 지원합니다.\n\n스토리지 관련 장애 진단의 첫 단계로 활용되며, 디스크의 물리적 결함을 사전에 감지하여 데이터 손실을 예방하는 데 도움이 됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-d Device", "description": "진단할 디스크 장치를 지정합니다"},
        {"flag": "-l", "description": "진단 가능한 디스크 목록을 표시합니다"},
        {"flag": "-c", "description": "인증 모드로 진단을 실행합니다"},
        {"flag": "-v", "description": "상세 진단 정보를 출력합니다"},
        {"flag": "-R", "description": "읽기 전용 테스트만 수행합니다"}
    ],
    "examples": [
        {"title": "특정 디스크 진단", "command": "diagdisk -d hdisk0", "explanation": "hdisk0 디스크에 대해 진단 테스트를 수행합니다"},
        {"title": "디스크 목록 확인", "command": "diagdisk -l", "explanation": "시스템에서 진단 가능한 모든 디스크 장치를 나열합니다"},
        {"title": "읽기 전용 진단", "command": "diagdisk -d hdisk1 -R", "explanation": "hdisk1에 대해 데이터 손상 위험 없이 읽기 전용 테스트를 수행합니다"}
    ],
    "related_commands": ["hdisk", "lspv", "chdev", "diagmenu"],
    "common_errors": [
        {"error": "Device hdisk0 is in use", "cause": "디스크가 사용 중이어서 독점 접근이 불가합니다", "solution": "디스크를 사용하는 파일시스템을 unmount한 후 진단을 실행하세요"},
        {"error": "No disks available for testing", "cause": "시스템에 진단 가능한 디스크가 없습니다", "solution": "lsdev -Cc disk로 디스크 장치 상태를 확인하세요"}
    ],
    "tips": "파괴 테스트 모드는 데이터를 삭제하므로 반드시 데이터가 없는 디스크에서만 사용하세요. 운영 중인 디스크는 읽기 전용 모드(-R)로 진단하세요.",
    "see_also": ["diag(1)", "lspv(1)", "errpt(1)"],
    "danger_level": "dangerous",
    "requires_root": True
})

commands.append({
    "name": "diagex",
    "synopsis": "diagex [-d Device] [-T TestMode] [-l]",
    "description": "diagex 명령은 확장 진단 테스트를 수행하는 도구입니다. 표준 진단으로 감지하기 어려운 간헐적 하드웨어 문제를 발견하기 위해 심층적인 테스트를 실행합니다.\n\n일반적인 진단 도구로 문제를 찾지 못했을 때 더 정밀한 테스트가 필요한 경우 사용합니다. 장시간 반복 테스트를 통해 간헐적 오류를 재현합니다.\n\nIBM 서비스 엔지니어의 지시에 따라 특정 하드웨어 구성 요소에 대한 확장 진단을 수행할 때 주로 활용됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-d Device", "description": "확장 진단할 장치를 지정합니다"},
        {"flag": "-T TestMode", "description": "테스트 모드를 지정합니다 (quick, full, extended)"},
        {"flag": "-l", "description": "사용 가능한 테스트 목록을 표시합니다"},
        {"flag": "-n Count", "description": "테스트 반복 횟수를 지정합니다"},
        {"flag": "-v", "description": "상세 출력 모드를 활성화합니다"}
    ],
    "examples": [
        {"title": "확장 진단 실행", "command": "diagex -d ent0 -T full", "explanation": "네트워크 어댑터 ent0에 대해 전체 확장 진단을 수행합니다"},
        {"title": "반복 테스트 실행", "command": "diagex -d hdisk0 -n 10", "explanation": "hdisk0에 대해 10회 반복 진단을 수행하여 간헐적 오류를 감지합니다"},
        {"title": "사용 가능한 테스트 확인", "command": "diagex -l", "explanation": "확장 진단에서 사용 가능한 모든 테스트 항목을 나열합니다"}
    ],
    "related_commands": ["diag", "diagmenu", "diagrpt"],
    "common_errors": [
        {"error": "Extended diagnostics not available for device", "cause": "해당 장치는 확장 진단을 지원하지 않습니다", "solution": "diagex -l로 지원되는 장치 목록을 확인하세요"},
        {"error": "Test timed out", "cause": "진단 테스트가 제한 시간 내에 완료되지 않았습니다", "solution": "장치가 응답하는지 확인하고 필요 시 IBM 지원에 문의하세요"}
    ],
    "tips": "확장 진단은 시간이 오래 걸릴 수 있으므로 충분한 유지보수 시간을 확보한 후 실행하세요. 반복 테스트 횟수를 늘리면 간헐적 오류 발견 확률이 높아집니다.",
    "see_also": ["diag(1)", "diagmenu(1)", "errpt(1)"],
    "danger_level": "caution",
    "requires_root": True
})

commands.append({
    "name": "diaglog",
    "synopsis": "diaglog [-o] [-s StartDate] [-e EndDate] [-r Resource]",
    "description": "diaglog 명령은 진단 로그를 조회하고 관리하는 도구입니다. 이전에 수행된 진단 테스트의 결과, 발견된 문제, 권장 조치 등을 확인할 수 있습니다.\n\n시스템 하드웨어 진단 이력을 추적하고, 반복적으로 발생하는 하드웨어 문제를 식별하는 데 유용합니다. 특정 기간이나 장치별로 필터링이 가능합니다.\n\nIBM 서비스 요청 시 진단 이력을 제공하거나, 하드웨어 교체 후 이전 진단 기록을 참조할 때 활용됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-o", "description": "진단 로그 내용을 출력합니다"},
        {"flag": "-s StartDate", "description": "조회 시작 날짜를 지정합니다"},
        {"flag": "-e EndDate", "description": "조회 종료 날짜를 지정합니다"},
        {"flag": "-r Resource", "description": "특정 리소스의 진단 로그만 필터링합니다"},
        {"flag": "-C", "description": "진단 로그를 초기화합니다"}
    ],
    "examples": [
        {"title": "전체 진단 로그 출력", "command": "diaglog -o", "explanation": "기록된 모든 진단 로그를 출력합니다"},
        {"title": "특정 장치 로그 조회", "command": "diaglog -o -r hdisk0", "explanation": "hdisk0 장치에 대한 진단 기록만 필터링하여 표시합니다"},
        {"title": "기간별 로그 조회", "command": "diaglog -o -s 0101000026 -e 0308000026", "explanation": "2026년 1월 1일부터 3월 8일까지의 진단 로그를 조회합니다"}
    ],
    "related_commands": ["diagrpt", "diagmenu", "errpt"],
    "common_errors": [
        {"error": "No diagnostic log entries found", "cause": "지정된 조건에 맞는 진단 기록이 없습니다", "solution": "날짜 범위를 넓히거나 필터 조건을 완화하세요"},
        {"error": "Cannot read diagnostic log", "cause": "진단 로그 파일에 접근할 수 없습니다", "solution": "root 권한으로 실행하고 /var/adm/ras 디렉터리의 권한을 확인하세요"}
    ],
    "tips": "정기적으로 diaglog를 확인하여 반복되는 하드웨어 경고를 조기에 발견하세요. 진단 기록은 IBM PMR 제출 시 필수 자료입니다.",
    "see_also": ["diagrpt(1)", "diagmenu(1)", "errpt(1)"],
    "danger_level": "safe",
    "requires_root": True
})

commands.append({
    "name": "diagmem",
    "synopsis": "diagmem [-c] [-l] [-v] [-s Size]",
    "description": "diagmem 명령은 시스템 메모리의 진단 테스트를 수행하는 도구입니다. 메모리 모듈의 기능적 무결성을 검증하고 결함이 있는 메모리 영역을 식별합니다.\n\n메모리 관련 오류가 errpt에 기록되거나 시스템이 불안정할 때 메모리 하드웨어를 검증하는 데 사용합니다. 다양한 패턴 테스트를 통해 메모리 결함을 감지합니다.\n\n메모리 증설이나 교체 후 새 메모리 모듈의 정상 동작을 확인하는 용도로도 활용됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-c", "description": "모든 메모리에 대해 진단을 실행합니다"},
        {"flag": "-l", "description": "진단 가능한 메모리 목록을 표시합니다"},
        {"flag": "-v", "description": "상세 진단 모드로 실행합니다"},
        {"flag": "-s Size", "description": "테스트할 메모리 크기를 지정합니다"},
        {"flag": "-p Pattern", "description": "특정 테스트 패턴을 사용합니다"}
    ],
    "examples": [
        {"title": "전체 메모리 진단", "command": "diagmem -c", "explanation": "시스템의 모든 메모리 모듈에 대해 진단 테스트를 수행합니다"},
        {"title": "메모리 목록 확인", "command": "diagmem -l", "explanation": "진단 가능한 메모리 장치의 목록을 표시합니다"},
        {"title": "상세 메모리 진단", "command": "diagmem -v -c", "explanation": "모든 메모리에 대해 상세 진단 정보를 출력하며 검사합니다"}
    ],
    "related_commands": ["lscfg", "prtconf", "vmstat", "diagmenu"],
    "common_errors": [
        {"error": "Memory diagnostics require system quiesce", "cause": "메모리 진단을 위해 시스템이 유휴 상태여야 합니다", "solution": "유지보수 모드에서 진단을 실행하세요"},
        {"error": "Insufficient resources for memory test", "cause": "테스트에 필요한 리소스가 부족합니다", "solution": "불필요한 프로세스를 종료한 후 다시 실행하세요"}
    ],
    "tips": "메모리 진단은 시스템 유지보수 모드에서 실행하는 것이 가장 정확합니다. 운영 중에는 제한적인 테스트만 가능합니다.",
    "see_also": ["diag(1)", "lscfg(1)", "vmstat(1)"],
    "danger_level": "caution",
    "requires_root": True
})

commands.append({
    "name": "diagmenu",
    "synopsis": "diagmenu [-d Device] [-c] [-A] [-e]",
    "description": "diagmenu 명령은 AIX 하드웨어 진단의 메인 메뉴 인터페이스를 제공하는 도구입니다. 텍스트 기반 메뉴를 통해 다양한 진단 작업을 선택하고 실행할 수 있습니다.\n\nAIX 시스템 진단의 중앙 허브 역할을 하며, 장치 선택, 테스트 모드 설정, 진단 결과 확인 등을 통합된 인터페이스에서 수행할 수 있습니다.\n\n시스템 관리자가 하드웨어 문제를 체계적으로 진단할 때 가장 먼저 실행하는 도구로, 모든 진단 하위 도구에 대한 접근점을 제공합니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-d Device", "description": "특정 장치에 대한 진단 메뉴를 바로 엽니다"},
        {"flag": "-c", "description": "콘솔 모드로 진단 메뉴를 실행합니다"},
        {"flag": "-A", "description": "고급 진단 모드를 활성화합니다"},
        {"flag": "-e", "description": "오류 로그 분석 모드로 진입합니다"},
        {"flag": "-s", "description": "서비스 모드 진단을 실행합니다"}
    ],
    "examples": [
        {"title": "진단 메뉴 실행", "command": "diagmenu", "explanation": "AIX 하드웨어 진단 메인 메뉴를 실행합니다"},
        {"title": "특정 장치 진단", "command": "diagmenu -d hdisk0", "explanation": "hdisk0 장치에 대한 진단 메뉴를 바로 엽니다"},
        {"title": "고급 진단 모드", "command": "diagmenu -A", "explanation": "고급 진단 옵션이 포함된 메뉴를 실행합니다"}
    ],
    "related_commands": ["diag", "diagcpu", "diagdisk", "diagmem"],
    "common_errors": [
        {"error": "Terminal type not supported", "cause": "현재 터미널이 진단 메뉴를 표시할 수 없습니다", "solution": "TERM 환경 변수를 vt100이나 xterm으로 설정하세요"},
        {"error": "Diagnostics are already running", "cause": "다른 진단 세션이 이미 실행 중입니다", "solution": "기존 진단 세션을 종료한 후 다시 실행하세요"}
    ],
    "tips": "diagmenu는 대화형 도구이므로 터미널 접속이 필요합니다. HMC 가상 콘솔이나 SSH 세션에서 실행할 수 있습니다.",
    "see_also": ["diag(1)", "diagstart(1)", "diagstop(1)"],
    "danger_level": "safe",
    "requires_root": True
})

commands.append({
    "name": "diagnet",
    "synopsis": "diagnet [-d Device] [-l] [-v] [-t TestType]",
    "description": "diagnet 명령은 네트워크 어댑터 및 관련 하드웨어의 진단 테스트를 수행하는 도구입니다. 네트워크 인터페이스의 물리적 연결, 데이터 전송, 루프백 테스트 등을 실행합니다.\n\n네트워크 연결 문제가 소프트웨어가 아닌 하드웨어에 기인하는지 판별할 때 사용합니다. 어댑터의 링크 상태, 패킷 전송 능력, 오류율 등을 검사합니다.\n\n네트워크 어댑터 교체 후 정상 동작 확인이나, 간헐적 네트워크 문제의 원인이 하드웨어인지 확인하는 데 활용됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-d Device", "description": "진단할 네트워크 장치를 지정합니다"},
        {"flag": "-l", "description": "진단 가능한 네트워크 장치 목록을 표시합니다"},
        {"flag": "-v", "description": "상세 진단 정보를 출력합니다"},
        {"flag": "-t TestType", "description": "테스트 유형을 지정합니다 (loopback, ping, full)"},
        {"flag": "-c Count", "description": "테스트 반복 횟수를 지정합니다"}
    ],
    "examples": [
        {"title": "네트워크 어댑터 진단", "command": "diagnet -d ent0", "explanation": "ent0 네트워크 어댑터에 대해 진단 테스트를 수행합니다"},
        {"title": "루프백 테스트", "command": "diagnet -d ent0 -t loopback", "explanation": "ent0 어댑터의 루프백 테스트를 실행하여 어댑터 자체의 동작을 검증합니다"},
        {"title": "네트워크 장치 목록", "command": "diagnet -l", "explanation": "진단 가능한 모든 네트워크 장치를 나열합니다"}
    ],
    "related_commands": ["ifconfig", "entstat", "netstat", "diagmenu"],
    "common_errors": [
        {"error": "Network adapter ent0 is in use", "cause": "네트워크 어댑터가 활성 상태여서 진단할 수 없습니다", "solution": "ifconfig ent0 down으로 인터페이스를 비활성화한 후 진단하세요"},
        {"error": "Loopback test failed", "cause": "어댑터 하드웨어에 결함이 있을 수 있습니다", "solution": "어댑터를 교체하거나 IBM 서비스에 문의하세요"}
    ],
    "tips": "네트워크 진단 시 어댑터를 비활성화해야 하므로, 원격 접속 중인 인터페이스가 아닌 다른 어댑터를 진단하세요. 원격 접속이 끊길 수 있습니다.",
    "see_also": ["diag(1)", "entstat(1)", "ifconfig(1)"],
    "danger_level": "caution",
    "requires_root": True
})

commands.append({
    "name": "diagrpt",
    "synopsis": "diagrpt [-o] [-s StartDate] [-e EndDate] [-d Device]",
    "description": "diagrpt 명령은 하드웨어 진단 결과 보고서를 생성하고 조회하는 도구입니다. 이전에 수행된 진단의 결과를 체계적으로 정리하여 보여줍니다.\n\n진단 테스트 후 결과를 확인하거나, IBM 서비스 요청 시 진단 보고서를 생성하여 제출하는 데 사용합니다. 장치별, 기간별로 필터링이 가능합니다.\n\n하드웨어 유지보수 이력 관리 및 장애 패턴 분석에 활용되며, 시스템 건전성 보고서 작성의 기초 자료로 사용됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-o", "description": "진단 보고서를 출력합니다"},
        {"flag": "-s StartDate", "description": "보고서 시작 날짜를 지정합니다"},
        {"flag": "-e EndDate", "description": "보고서 종료 날짜를 지정합니다"},
        {"flag": "-d Device", "description": "특정 장치의 진단 보고서만 조회합니다"},
        {"flag": "-f Format", "description": "출력 형식을 지정합니다 (text, xml)"}
    ],
    "examples": [
        {"title": "진단 보고서 출력", "command": "diagrpt -o", "explanation": "모든 진단 결과를 보고서 형태로 출력합니다"},
        {"title": "장치별 보고서", "command": "diagrpt -o -d hdisk0", "explanation": "hdisk0 장치에 대한 진단 결과만 필터링하여 표시합니다"},
        {"title": "기간별 보고서", "command": "diagrpt -o -s 0101000026 -e 0308000026", "explanation": "2026년 1월부터 3월까지의 진단 결과를 조회합니다"}
    ],
    "related_commands": ["diaglog", "diagmenu", "errpt"],
    "common_errors": [
        {"error": "No diagnostic reports available", "cause": "진단이 수행된 적이 없거나 보고서가 삭제되었습니다", "solution": "먼저 진단을 수행한 후 보고서를 조회하세요"},
        {"error": "Invalid date format", "cause": "날짜 형식이 올바르지 않습니다", "solution": "MMDDHHMMYY 형식으로 날짜를 입력하세요"}
    ],
    "tips": "IBM PMR(Problem Management Report) 생성 시 diagrpt 출력을 첨부하면 서비스 처리가 빨라집니다.",
    "see_also": ["diaglog(1)", "diagmenu(1)", "snap(1)"],
    "danger_level": "safe",
    "requires_root": True
})

commands.append({
    "name": "diagstart",
    "synopsis": "diagstart [-d Device] [-c] [-A]",
    "description": "diagstart 명령은 하드웨어 진단 세션을 시작하는 도구입니다. 백그라운드에서 진단 환경을 초기화하고 지정된 장치에 대한 테스트를 시작합니다.\n\n자동화된 진단 스크립트에서 진단 세션을 프로그래밍 방식으로 시작할 때 사용합니다. diagmenu와 달리 비대화형 모드를 지원합니다.\n\n정기적인 하드웨어 점검을 cron으로 자동화하거나, 시스템 모니터링 스크립트에서 진단을 트리거할 때 활용됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-d Device", "description": "진단할 장치를 지정합니다"},
        {"flag": "-c", "description": "콘솔 모드로 시작합니다"},
        {"flag": "-A", "description": "고급 진단 모드로 시작합니다"},
        {"flag": "-B", "description": "백그라운드에서 진단을 실행합니다"},
        {"flag": "-e", "description": "오류 로그 분석 모드로 시작합니다"}
    ],
    "examples": [
        {"title": "진단 세션 시작", "command": "diagstart -d hdisk0", "explanation": "hdisk0 장치에 대한 진단 세션을 시작합니다"},
        {"title": "백그라운드 진단", "command": "diagstart -B -d ent0", "explanation": "ent0 어댑터 진단을 백그라운드에서 실행합니다"},
        {"title": "오류 분석 모드", "command": "diagstart -e", "explanation": "오류 로그 기반 진단 분석을 시작합니다"}
    ],
    "related_commands": ["diagstop", "diagmenu", "diag"],
    "common_errors": [
        {"error": "Diagnostic session already active", "cause": "이미 진단 세션이 실행 중입니다", "solution": "diagstop으로 기존 세션을 종료한 후 다시 시작하세요"},
        {"error": "Device not available for diagnostics", "cause": "장치가 진단 모드로 전환할 수 없는 상태입니다", "solution": "장치가 Available 상태인지 lsdev로 확인하세요"}
    ],
    "tips": "자동화된 진단 실행 시 diagstart와 diagstop을 짝으로 사용하여 진단 세션이 정상적으로 종료되도록 하세요.",
    "see_also": ["diagstop(1)", "diagmenu(1)", "diag(1)"],
    "danger_level": "caution",
    "requires_root": True
})

commands.append({
    "name": "diagstop",
    "synopsis": "diagstop [-f] [-q]",
    "description": "diagstop 명령은 실행 중인 하드웨어 진단 세션을 중지하는 도구입니다. diagstart로 시작된 진단을 정상적으로 종료하고 리소스를 해제합니다.\n\n진단 세션이 완료되었거나, 진행 중인 진단을 강제로 중단해야 할 때 사용합니다. 정상 종료와 강제 종료를 모두 지원합니다.\n\n진단 세션이 정상적으로 종료되지 않으면 장치가 진단 모드에 남아 정상 사용이 불가능할 수 있으므로, 반드시 diagstop으로 세션을 정리해야 합니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-f", "description": "진단 세션을 강제로 종료합니다"},
        {"flag": "-q", "description": "조용한 모드로 종료합니다"},
        {"flag": "-d Device", "description": "특정 장치의 진단만 중지합니다"},
        {"flag": "-a", "description": "모든 활성 진단 세션을 종료합니다"},
        {"flag": "-w", "description": "진단 완료를 대기한 후 종료합니다"}
    ],
    "examples": [
        {"title": "진단 세션 중지", "command": "diagstop", "explanation": "현재 실행 중인 진단 세션을 정상적으로 종료합니다"},
        {"title": "강제 종료", "command": "diagstop -f", "explanation": "응답하지 않는 진단 세션을 강제로 종료합니다"},
        {"title": "모든 세션 종료", "command": "diagstop -a", "explanation": "시스템에서 실행 중인 모든 진단 세션을 종료합니다"}
    ],
    "related_commands": ["diagstart", "diagmenu", "diag"],
    "common_errors": [
        {"error": "No diagnostic session to stop", "cause": "실행 중인 진단 세션이 없습니다", "solution": "diagstart로 진단이 실행 중인지 확인하세요"},
        {"error": "Cannot stop: test in progress", "cause": "진단 테스트가 실행 중이어서 정상 종료할 수 없습니다", "solution": "-f 옵션으로 강제 종료하세요"}
    ],
    "tips": "진단 후에는 반드시 diagstop을 실행하여 장치가 정상 모드로 돌아가도록 하세요. 강제 종료(-f)는 장치 상태가 비정상이 될 수 있으므로 최후의 수단으로 사용하세요.",
    "see_also": ["diagstart(1)", "diagmenu(1)", "diag(1)"],
    "danger_level": "caution",
    "requires_root": True
})

commands.append({
    "name": "diagsum",
    "synopsis": "diagsum [-o] [-v] [-d Device]",
    "description": "diagsum 명령은 진단 결과의 요약 보고서를 생성하는 도구입니다. 여러 진단 테스트의 결과를 간결하게 요약하여 시스템 전반의 건전성 상태를 파악할 수 있습니다.\n\n전체 시스템 진단 후 결과를 빠르게 개관할 때 유용합니다. 개별 장치의 통과/실패 상태를 한눈에 확인할 수 있으며, 문제가 있는 장치만 선별적으로 확인할 수 있습니다.\n\n경영진이나 관리자에게 시스템 상태를 보고할 때 간결한 요약 형태로 제공하기에 적합합니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-o", "description": "요약 보고서를 출력합니다"},
        {"flag": "-v", "description": "상세 요약 정보를 표시합니다"},
        {"flag": "-d Device", "description": "특정 장치의 요약만 표시합니다"},
        {"flag": "-f Format", "description": "출력 형식을 지정합니다"},
        {"flag": "-p", "description": "실패한 항목만 표시합니다"}
    ],
    "examples": [
        {"title": "진단 요약 출력", "command": "diagsum -o", "explanation": "전체 진단 결과의 요약을 출력합니다"},
        {"title": "실패 항목만 확인", "command": "diagsum -o -p", "explanation": "진단에서 실패한 항목만 선별하여 표시합니다"},
        {"title": "상세 요약", "command": "diagsum -o -v", "explanation": "각 장치의 상세 진단 상태를 포함한 요약을 출력합니다"}
    ],
    "related_commands": ["diagrpt", "diaglog", "diagmenu"],
    "common_errors": [
        {"error": "No diagnostic data available", "cause": "진단이 수행된 적이 없습니다", "solution": "먼저 diagmenu나 diagstart로 진단을 수행하세요"},
        {"error": "Summary generation failed", "cause": "진단 데이터가 손상되었습니다", "solution": "진단 로그를 초기화하고 진단을 다시 수행하세요"}
    ],
    "tips": "정기 점검 후 diagsum -o -p로 실패 항목만 빠르게 확인하면 문제 있는 장치를 신속하게 식별할 수 있습니다.",
    "see_also": ["diagrpt(1)", "diaglog(1)", "diagmenu(1)"],
    "danger_level": "safe",
    "requires_root": True
})

commands.append({
    "name": "dmpfmt",
    "synopsis": "dmpfmt [-d DumpFile] [-o OutputFile] [-f Format]",
    "description": "dmpfmt 명령은 시스템 덤프 파일을 포맷하고 읽기 쉬운 형태로 변환하는 도구입니다. 원시 덤프 데이터를 구조화된 텍스트로 변환하여 분석을 용이하게 합니다.\n\n시스템 덤프 파일을 사람이 읽을 수 있는 형식으로 변환하여 장애 분석을 지원합니다. crash나 kdb와 함께 사용하여 덤프 분석의 효율성을 높입니다.\n\nIBM 서비스팀에 덤프 분석 결과를 전달하거나, 장애 보고서를 작성할 때 포맷된 덤프 출력을 활용합니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-d DumpFile", "description": "포맷할 덤프 파일의 경로를 지정합니다"},
        {"flag": "-o OutputFile", "description": "포맷된 출력의 저장 파일을 지정합니다"},
        {"flag": "-f Format", "description": "출력 형식을 지정합니다"},
        {"flag": "-s Section", "description": "특정 섹션만 포맷합니다"},
        {"flag": "-v", "description": "상세 출력 모드를 활성화합니다"}
    ],
    "examples": [
        {"title": "덤프 파일 포맷", "command": "dmpfmt -d /var/adm/ras/vmcore.0", "explanation": "시스템 덤프 파일을 읽기 쉬운 형식으로 변환하여 출력합니다"},
        {"title": "파일로 저장", "command": "dmpfmt -d /var/adm/ras/vmcore.0 -o /tmp/dump_formatted.txt", "explanation": "포맷된 덤프 내용을 파일로 저장합니다"},
        {"title": "상세 포맷", "command": "dmpfmt -d /var/adm/ras/vmcore.0 -v", "explanation": "상세 정보를 포함하여 덤프를 포맷합니다"}
    ],
    "related_commands": ["crash", "kdb", "savecore", "sysdumpdev"],
    "common_errors": [
        {"error": "Cannot open dump file", "cause": "덤프 파일이 존재하지 않거나 접근 권한이 없습니다", "solution": "파일 경로와 권한을 확인하세요"},
        {"error": "Invalid dump format", "cause": "덤프 파일이 손상되었거나 지원되지 않는 형식입니다", "solution": "savecore로 덤프를 다시 추출하거나 덤프 파일 무결성을 확인하세요"}
    ],
    "tips": "dmpfmt 출력을 파일로 저장하여 IBM 서비스팀에 전달하면 원격 분석이 가능합니다. 대용량 덤프는 -s 옵션으로 필요한 섹션만 추출하세요.",
    "see_also": ["crash(1)", "kdb(1)", "savecore(1)"],
    "danger_level": "safe",
    "requires_root": True
})

commands.append({
    "name": "dumpcheck",
    "synopsis": "dumpcheck [-p] [-s] [-v]",
    "description": "dumpcheck 명령은 시스템 덤프 장치의 구성 상태를 점검하는 도구입니다. 덤프 장치가 올바르게 설정되어 있고 충분한 공간이 있는지 확인합니다.\n\n시스템 장애 발생 시 덤프가 정상적으로 수집될 수 있도록 사전에 덤프 환경을 점검하는 예방적 도구입니다. 덤프 장치의 크기, 접근성, 설정 상태를 종합적으로 확인합니다.\n\n시스템 메모리 변경, 덤프 장치 재구성 후에 반드시 실행하여 덤프 환경이 정상인지 검증해야 합니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-p", "description": "주 덤프 장치를 점검합니다"},
        {"flag": "-s", "description": "보조 덤프 장치를 점검합니다"},
        {"flag": "-v", "description": "상세 점검 결과를 표시합니다"},
        {"flag": "-a", "description": "모든 덤프 장치를 점검합니다"},
        {"flag": "-f", "description": "자동 수정 모드로 실행합니다"}
    ],
    "examples": [
        {"title": "덤프 환경 점검", "command": "dumpcheck -a -v", "explanation": "모든 덤프 장치의 상태를 상세하게 점검합니다"},
        {"title": "주 덤프 장치 확인", "command": "dumpcheck -p", "explanation": "주 덤프 장치의 구성 상태와 가용 공간을 점검합니다"},
        {"title": "보조 덤프 장치 확인", "command": "dumpcheck -s", "explanation": "보조 덤프 장치가 올바르게 설정되어 있는지 확인합니다"}
    ],
    "related_commands": ["sysdumpdev", "mkdump", "chdump", "lsdump"],
    "common_errors": [
        {"error": "Dump device too small", "cause": "덤프 장치의 크기가 시스템 메모리보다 작습니다", "solution": "덤프 논리 볼륨을 확장하거나 압축 덤프를 활성화하세요"},
        {"error": "No dump device configured", "cause": "덤프 장치가 구성되지 않았습니다", "solution": "sysdumpdev로 덤프 장치를 구성하세요"}
    ],
    "tips": "메모리 업그레이드 후에는 반드시 dumpcheck를 실행하여 덤프 장치가 충분한 크기인지 확인하세요. 덤프 실패는 장애 분석을 불가능하게 만듭니다.",
    "see_also": ["sysdumpdev(1)", "mkdump(1)", "chdump(1)"],
    "danger_level": "safe",
    "requires_root": True
})

with open("/tmp/diag_part2.json", "w", encoding="utf-8") as f:
    json.dump(commands, f, ensure_ascii=False, indent=2)
print(f"Part 2: {len(commands)} commands written")
