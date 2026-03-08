import json

commands = []

commands.append({
    "name": "errclear",
    "synopsis": "errclear [-d ErrorID] [-J Label] [-N Resource] [-T Type] Days",
    "description": "errclear 명령은 오류 로그에서 지정된 조건에 맞는 항목을 삭제하는 도구입니다. 날짜 기준, 오류 유형, 리소스별로 오류 로그 항목을 선별적으로 제거할 수 있습니다.\n\n오류 로그가 너무 커지면 시스템 성능에 영향을 줄 수 있으므로, 정기적으로 오래된 오류 항목을 정리하는 데 사용합니다.\n\n운영 환경에서 cron을 통해 자동으로 오류 로그를 관리하거나, 특정 문제 해결 후 관련 오류 로그를 정리할 때 활용됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "Days", "description": "지정된 일수보다 오래된 항목을 삭제합니다 (0은 모든 항목)"},
        {"flag": "-d ErrorID", "description": "특정 오류 ID의 항목만 삭제합니다"},
        {"flag": "-J Label", "description": "특정 오류 레이블의 항목만 삭제합니다"},
        {"flag": "-N Resource", "description": "특정 리소스 관련 항목만 삭제합니다"},
        {"flag": "-T Type", "description": "오류 유형별로 삭제합니다 (PERM, TEMP, INFO)"}
    ],
    "examples": [
        {"title": "30일 이상 된 로그 삭제", "command": "errclear 30", "explanation": "30일 이상 된 모든 오류 로그 항목을 삭제합니다"},
        {"title": "모든 오류 로그 삭제", "command": "errclear 0", "explanation": "오류 로그의 모든 항목을 삭제합니다. 주의하여 사용하세요"},
        {"title": "특정 리소스 로그 삭제", "command": "errclear -N hdisk0 0", "explanation": "hdisk0 관련 모든 오류 로그 항목을 삭제합니다"}
    ],
    "related_commands": ["errpt", "errdemon", "errinstall"],
    "common_errors": [
        {"error": "errclear: not authorized", "cause": "오류 로그를 삭제할 권한이 없습니다", "solution": "root 권한으로 실행하세요"},
        {"error": "Error log is locked", "cause": "다른 프로세스가 오류 로그를 사용 중입니다", "solution": "잠시 후 다시 시도하세요"}
    ],
    "tips": "errclear 0을 실행하면 모든 오류 로그가 삭제되므로, 삭제 전에 반드시 errpt로 현재 로그를 백업하세요. cron에 errclear 30을 등록하면 자동 로그 관리가 가능합니다.",
    "see_also": ["errpt(1)", "errdemon(1)", "errlogger(1)"],
    "danger_level": "caution",
    "requires_root": True
})

commands.append({
    "name": "errdemon",
    "synopsis": "errdemon [-l] [-s LogSize] [-B BufferSize] [-d]",
    "description": "errdemon 명령은 오류 로깅 데몬을 관리하는 도구입니다. 오류 로그 파일의 크기, 버퍼 크기 등을 설정하고 데몬의 상태를 관리합니다.\n\n시스템 오류 로깅 인프라의 핵심 구성 요소로, 오류 로그 파일의 최대 크기와 메모리 버퍼를 조정하여 로깅 성능을 최적화합니다.\n\n오류 로깅이 정상적으로 동작하지 않을 때 데몬 상태를 점검하고 재시작하는 데 사용됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-l", "description": "현재 오류 로깅 데몬의 설정을 표시합니다"},
        {"flag": "-s LogSize", "description": "오류 로그 파일의 최대 크기를 설정합니다"},
        {"flag": "-B BufferSize", "description": "메모리 버퍼 크기를 설정합니다"},
        {"flag": "-d", "description": "오류 로깅 데몬을 중지합니다"},
        {"flag": "-i", "description": "오류 로깅 데몬을 시작합니다"}
    ],
    "examples": [
        {"title": "데몬 설정 확인", "command": "errdemon -l", "explanation": "현재 오류 로깅 데몬의 구성 상태를 표시합니다"},
        {"title": "로그 크기 변경", "command": "errdemon -s 2097152", "explanation": "오류 로그 파일의 최대 크기를 2MB로 설정합니다"},
        {"title": "버퍼 크기 변경", "command": "errdemon -B 32768", "explanation": "오류 로깅 메모리 버퍼를 32KB로 설정합니다"}
    ],
    "related_commands": ["errpt", "errclear", "errlogger"],
    "common_errors": [
        {"error": "Error logging daemon not running", "cause": "오류 로깅 데몬이 실행되지 않고 있습니다", "solution": "errdemon -i로 데몬을 시작하세요"},
        {"error": "Invalid log size", "cause": "지정된 로그 크기가 유효하지 않습니다", "solution": "바이트 단위의 유효한 크기 값을 지정하세요"}
    ],
    "tips": "오류 로그 크기가 너무 작으면 중요한 오류가 덮어쓰여질 수 있고, 너무 크면 디스크 공간을 낭비합니다. 시스템 규모에 맞는 적절한 크기를 설정하세요.",
    "see_also": ["errpt(1)", "errclear(1)", "errlogger(1)"],
    "danger_level": "caution",
    "requires_root": True
})

commands.append({
    "name": "errinstall",
    "synopsis": "errinstall [-f FileName] [-z] [-q]",
    "description": "errinstall 명령은 오류 레코드 템플릿을 오류 로깅 시스템에 설치하는 도구입니다. 새로운 하드웨어나 소프트웨어의 오류 정의를 시스템에 추가합니다.\n\n새로운 장치 드라이버나 소프트웨어 패키지에 포함된 오류 템플릿을 설치할 때 사용합니다. 템플릿이 없으면 해당 오류가 올바르게 기록되지 않습니다.\n\n소프트웨어 개발자가 자체 오류 템플릿을 만들어 배포하거나, IBM 패치 적용 시 자동으로 호출되는 경우가 많습니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-f FileName", "description": "설치할 오류 템플릿 파일을 지정합니다"},
        {"flag": "-z", "description": "기존 템플릿을 덮어씁니다"},
        {"flag": "-q", "description": "조용한 모드로 설치합니다"},
        {"flag": "-u", "description": "오류 템플릿을 제거합니다"},
        {"flag": "-l", "description": "설치된 템플릿 목록을 표시합니다"}
    ],
    "examples": [
        {"title": "오류 템플릿 설치", "command": "errinstall -f /tmp/myerr.add", "explanation": "지정된 파일의 오류 템플릿을 시스템에 설치합니다"},
        {"title": "기존 템플릿 덮어쓰기", "command": "errinstall -z -f /tmp/updated_err.add", "explanation": "기존에 설치된 템플릿을 새 버전으로 덮어씁니다"},
        {"title": "템플릿 제거", "command": "errinstall -u -f /tmp/myerr.add", "explanation": "설치된 오류 템플릿을 시스템에서 제거합니다"}
    ],
    "related_commands": ["errdemon", "errpt", "errmsg"],
    "common_errors": [
        {"error": "Template file not found", "cause": "지정된 템플릿 파일이 존재하지 않습니다", "solution": "파일 경로를 확인하세요"},
        {"error": "Duplicate template ID", "cause": "동일한 ID의 템플릿이 이미 존재합니다", "solution": "-z 옵션으로 기존 템플릿을 덮어쓰세요"}
    ],
    "tips": "커스텀 오류 템플릿을 설치할 때는 고유한 오류 ID를 사용하여 기존 시스템 템플릿과 충돌하지 않도록 주의하세요.",
    "see_also": ["errdemon(1)", "errpt(1)", "errmsg(1)"],
    "danger_level": "caution",
    "requires_root": True
})

commands.append({
    "name": "errlogger",
    "synopsis": "errlogger Message",
    "description": "errlogger 명령은 사용자 정의 메시지를 오류 로그에 기록하는 도구입니다. 관리 작업이나 중요 이벤트를 오류 로그에 수동으로 기록할 수 있습니다.\n\n시스템 유지보수 시작/종료, 중요한 구성 변경, 애플리케이션 배포 등의 이벤트를 오류 로그에 타임스탬프와 함께 기록합니다.\n\n장애 분석 시 관리 작업 이력이 오류 로그에 함께 기록되어 있으면 문제 발생 시점의 상황을 파악하는 데 큰 도움이 됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "Message", "description": "오류 로그에 기록할 메시지 텍스트입니다"},
        {"flag": "-p Priority", "description": "메시지의 우선순위를 지정합니다"},
        {"flag": "-t Type", "description": "메시지 유형을 지정합니다"},
        {"flag": "-f", "description": "표준 입력에서 메시지를 읽습니다"},
        {"flag": "-s Source", "description": "메시지의 소스를 지정합니다"}
    ],
    "examples": [
        {"title": "유지보수 기록", "command": "errlogger \"System maintenance started by admin\"", "explanation": "시스템 유지보수 시작을 오류 로그에 기록합니다"},
        {"title": "구성 변경 기록", "command": "errlogger \"Network configuration changed: ent0 IP updated\"", "explanation": "네트워크 구성 변경 이력을 오류 로그에 남깁니다"},
        {"title": "배포 기록", "command": "errlogger \"Application v2.1 deployed successfully\"", "explanation": "애플리케이션 배포 완료를 기록합니다"}
    ],
    "related_commands": ["errpt", "errdemon", "logger"],
    "common_errors": [
        {"error": "errlogger: message too long", "cause": "메시지가 최대 길이를 초과했습니다", "solution": "메시지를 230자 이하로 줄이세요"},
        {"error": "Error logging not available", "cause": "오류 로깅 데몬이 실행되지 않고 있습니다", "solution": "errdemon이 실행 중인지 확인하세요"}
    ],
    "tips": "유지보수 작업 전후로 errlogger를 사용하여 작업 내역을 기록하면 나중에 장애 분석 시 타임라인 구성에 도움이 됩니다.",
    "see_also": ["errpt(1)", "errdemon(1)", "logger(1)"],
    "danger_level": "safe",
    "requires_root": True
})

commands.append({
    "name": "errmsg",
    "synopsis": "errmsg [-w FileName] [-r] [-l]",
    "description": "errmsg 명령은 오류 메시지 카탈로그를 관리하는 도구입니다. 오류 메시지의 추가, 수정, 삭제 및 조회 기능을 제공합니다.\n\n시스템의 오류 메시지를 사용자 정의하거나, 새로운 오류 메시지를 카탈로그에 추가할 때 사용합니다. 각 오류 ID에 대한 설명, 원인, 조치 방법 등을 포함합니다.\n\n커스텀 애플리케이션의 오류 메시지를 시스템 오류 프레임워크에 통합하거나, 기존 메시지를 현지화할 때 활용됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-w FileName", "description": "오류 메시지를 파일에서 읽어 카탈로그에 추가합니다"},
        {"flag": "-r", "description": "오류 메시지를 카탈로그에서 제거합니다"},
        {"flag": "-l", "description": "카탈로그의 메시지를 나열합니다"},
        {"flag": "-d ErrorID", "description": "특정 오류 ID의 메시지를 표시합니다"},
        {"flag": "-q", "description": "조용한 모드로 실행합니다"}
    ],
    "examples": [
        {"title": "오류 메시지 추가", "command": "errmsg -w /tmp/errmsg.add", "explanation": "파일에 정의된 오류 메시지를 카탈로그에 추가합니다"},
        {"title": "메시지 카탈로그 조회", "command": "errmsg -l", "explanation": "등록된 모든 오류 메시지를 나열합니다"},
        {"title": "특정 오류 메시지 확인", "command": "errmsg -d AA1B2C3D", "explanation": "지정된 오류 ID의 상세 메시지를 표시합니다"}
    ],
    "related_commands": ["errpt", "errinstall", "errdemon"],
    "common_errors": [
        {"error": "Invalid message format", "cause": "메시지 파일의 형식이 올바르지 않습니다", "solution": "IBM 문서의 오류 메시지 형식을 참조하여 파일을 수정하세요"},
        {"error": "Message ID already exists", "cause": "동일한 ID의 메시지가 이미 존재합니다", "solution": "고유한 메시지 ID를 사용하세요"}
    ],
    "tips": "오류 메시지에는 항상 원인과 해결 방법을 포함하세요. 운영 담당자가 메시지만 보고도 조치할 수 있도록 구체적으로 작성하는 것이 좋습니다.",
    "see_also": ["errpt(1)", "errinstall(1)", "errdemon(1)"],
    "danger_level": "safe",
    "requires_root": True
})

commands.append({
    "name": "errpt",
    "synopsis": "errpt [-a] [-d H,S,O,U] [-j ErrorID] [-N Resource] [-s StartDate] [-e EndDate] [-T Type] [-c]",
    "description": "errpt 명령은 AIX 오류 로그를 조회하고 보고서를 생성하는 핵심 진단 도구입니다. 시스템에서 발생한 하드웨어 및 소프트웨어 오류를 날짜, 유형, 리소스 등 다양한 조건으로 필터링하여 확인할 수 있습니다.\n\nAIX 시스템 관리에서 가장 빈번하게 사용되는 진단 명령 중 하나로, 시스템 장애의 원인을 파악하는 첫 단계입니다. 상세 모드(-a)에서는 각 오류의 원인, 설명, 권장 조치 등을 확인할 수 있습니다.\n\n시스템 모니터링 스크립트, 장애 분석, IBM 서비스 요청 시 필수적으로 사용되며, 하드웨어 예측 장애(Predictive Failure Analysis) 정보도 확인할 수 있습니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-a", "description": "상세 보고서를 출력합니다 (원인, 설명, 권장 조치 포함)"},
        {"flag": "-d H,S,O,U", "description": "오류 클래스를 필터링합니다 (H:하드웨어, S:소프트웨어, O:운영자, U:알수없음)"},
        {"flag": "-j ErrorID", "description": "특정 오류 ID만 조회합니다"},
        {"flag": "-N Resource", "description": "특정 리소스 관련 오류만 표시합니다"},
        {"flag": "-T Type", "description": "오류 유형을 필터링합니다 (PERM, TEMP, PERF, PEND, INFO, UNKN)"}
    ],
    "examples": [
        {"title": "최근 오류 로그 조회", "command": "errpt", "explanation": "시스템의 최근 오류 로그를 요약 형태로 표시합니다"},
        {"title": "하드웨어 오류 상세 조회", "command": "errpt -a -d H", "explanation": "하드웨어 관련 오류만 필터링하여 상세 정보를 표시합니다"},
        {"title": "특정 리소스 오류 조회", "command": "errpt -a -N hdisk0 -s 0301000026", "explanation": "2026년 3월 이후 hdisk0 관련 오류를 상세히 조회합니다"}
    ],
    "related_commands": ["errclear", "errdemon", "alog", "snap"],
    "common_errors": [
        {"error": "Error log empty", "cause": "오류 로그에 기록된 항목이 없거나 errclear로 삭제되었습니다", "solution": "errdemon이 정상 실행 중인지 확인하세요"},
        {"error": "Invalid date format", "cause": "날짜 형식이 MMDDHHMMYY가 아닙니다", "solution": "올바른 형식(MMDDHHMMYY)으로 날짜를 입력하세요"}
    ],
    "tips": "errpt -a -d H -T PERM으로 영구 하드웨어 오류를 정기적으로 모니터링하세요. PEND 유형은 예측 장애를 의미하므로 즉시 대응이 필요합니다.",
    "see_also": ["errclear(1)", "errdemon(1)", "alog(1)"],
    "danger_level": "safe",
    "requires_root": False
})

commands.append({
    "name": "errupdate",
    "synopsis": "errupdate [-f FileName] [-h] [-q]",
    "description": "errupdate 명령은 오류 레코드 템플릿 저장소를 업데이트하는 도구입니다. 오류 알림, 로그 동작 등의 속성을 일괄적으로 수정할 수 있습니다.\n\n오류 로깅 시스템의 동작을 대규모로 변경할 때 사용합니다. 파일에 정의된 업데이트 내용을 일괄 적용하여 여러 오류 템플릿을 한 번에 수정합니다.\n\n시스템 구성 표준화나 오류 알림 정책 변경 시 여러 오류 템플릿을 일관되게 업데이트하는 데 효율적입니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-f FileName", "description": "업데이트 내용이 포함된 파일을 지정합니다"},
        {"flag": "-h", "description": "파일 형식 도움말을 표시합니다"},
        {"flag": "-q", "description": "조용한 모드로 실행합니다"},
        {"flag": "-c", "description": "업데이트 전 유효성 검사만 수행합니다"},
        {"flag": "-v", "description": "상세 모드로 실행합니다"}
    ],
    "examples": [
        {"title": "오류 템플릿 업데이트", "command": "errupdate -f /tmp/errupdate.input", "explanation": "파일에 정의된 내용으로 오류 템플릿을 일괄 업데이트합니다"},
        {"title": "유효성 검사", "command": "errupdate -c -f /tmp/errupdate.input", "explanation": "실제 적용 전에 업데이트 파일의 유효성을 검사합니다"},
        {"title": "형식 도움말", "command": "errupdate -h", "explanation": "업데이트 파일의 형식과 사용법을 표시합니다"}
    ],
    "related_commands": ["errinstall", "errpt", "cherr"],
    "common_errors": [
        {"error": "Syntax error in input file", "cause": "업데이트 파일의 형식이 올바르지 않습니다", "solution": "errupdate -h로 올바른 파일 형식을 확인하세요"},
        {"error": "Template not found", "cause": "업데이트 대상 템플릿이 존재하지 않습니다", "solution": "errinstall로 먼저 템플릿을 설치하세요"}
    ],
    "tips": "대규모 업데이트 전에 반드시 -c 옵션으로 유효성 검사를 수행하세요. 잘못된 업데이트는 오류 로깅 시스템의 동작을 망가뜨릴 수 있습니다.",
    "see_also": ["errinstall(1)", "errpt(1)", "cherr(1)"],
    "danger_level": "caution",
    "requires_root": True
})

commands.append({
    "name": "fwdiag",
    "synopsis": "fwdiag [-l] [-d Device] [-v] [-r]",
    "description": "fwdiag 명령은 펌웨어 수준의 진단을 수행하는 도구입니다. 시스템 펌웨어, 어댑터 펌웨어, 관리 콘솔 펌웨어 등의 상태를 검사합니다.\n\n펌웨어 관련 문제가 의심될 때 펌웨어의 무결성과 버전을 확인하고, 펌웨어 수준의 자가 진단 테스트를 실행합니다.\n\n펌웨어 업데이트 전후로 펌웨어 상태를 검증하거나, 하드웨어 진단에서 원인을 찾지 못했을 때 펌웨어 수준의 문제를 조사하는 데 사용됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-l", "description": "펌웨어 진단 가능한 장치 목록을 표시합니다"},
        {"flag": "-d Device", "description": "특정 장치의 펌웨어를 진단합니다"},
        {"flag": "-v", "description": "상세 진단 정보를 출력합니다"},
        {"flag": "-r", "description": "이전 진단 결과를 표시합니다"},
        {"flag": "-u", "description": "펌웨어 버전 정보를 표시합니다"}
    ],
    "examples": [
        {"title": "펌웨어 진단 실행", "command": "fwdiag -d sys0", "explanation": "시스템 펌웨어에 대한 진단을 수행합니다"},
        {"title": "펌웨어 장치 목록", "command": "fwdiag -l", "explanation": "펌웨어 진단이 가능한 모든 장치를 나열합니다"},
        {"title": "펌웨어 상세 진단", "command": "fwdiag -d fcs0 -v", "explanation": "Fibre Channel 어댑터의 펌웨어를 상세 모드로 진단합니다"}
    ],
    "related_commands": ["lsmcode", "invscout", "diagmenu"],
    "common_errors": [
        {"error": "Firmware diagnostics not supported", "cause": "해당 장치는 펌웨어 진단을 지원하지 않습니다", "solution": "fwdiag -l로 지원되는 장치를 확인하세요"},
        {"error": "Cannot access firmware", "cause": "펌웨어에 접근할 수 없습니다", "solution": "장치 상태를 확인하고 root 권한으로 실행하세요"}
    ],
    "tips": "펌웨어 업데이트 전에 fwdiag로 현재 펌웨어 상태를 기록해 두면, 업데이트 후 문제 발생 시 비교 기준으로 활용할 수 있습니다.",
    "see_also": ["lsmcode(1)", "invscout(1)", "diagmenu(1)"],
    "danger_level": "safe",
    "requires_root": True
})

commands.append({
    "name": "kdb",
    "synopsis": "kdb [-d DumpFile] [-n NameList] [-L]",
    "description": "kdb 명령은 AIX 커널 디버거로, 시스템 덤프 분석이나 라이브 커널 디버깅에 사용되는 강력한 진단 도구입니다. 커널 데이터 구조, 프로세스 상태, 메모리 맵 등을 상세히 검사할 수 있습니다.\n\nAIX 커널 문제를 분석하는 가장 강력한 도구로, 시스템 행 업, 패닉, 성능 저하 등의 근본 원인을 파악할 때 사용합니다. 다양한 하위 명령을 통해 커널의 모든 측면을 탐색할 수 있습니다.\n\nIBM 레벨 3 지원팀이 고급 장애 분석 시 주로 사용하며, crash와 함께 AIX 커널 진단의 핵심 도구입니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-d DumpFile", "description": "분석할 덤프 파일을 지정합니다"},
        {"flag": "-n NameList", "description": "커널 심볼 파일을 지정합니다"},
        {"flag": "-L", "description": "라이브 커널을 분석합니다"},
        {"flag": "-s", "description": "커널 심볼을 로드합니다"},
        {"flag": "-w OutputFile", "description": "출력을 파일로 저장합니다"}
    ],
    "examples": [
        {"title": "덤프 파일 분석", "command": "kdb /var/adm/ras/vmcore.0", "explanation": "시스템 덤프 파일을 kdb로 열어 분석합니다"},
        {"title": "라이브 커널 분석", "command": "kdb -L", "explanation": "현재 실행 중인 시스템의 커널 메모리를 실시간으로 분석합니다"},
        {"title": "결과 파일 저장", "command": "kdb -d /var/adm/ras/vmcore.0 -w /tmp/kdb_output.txt", "explanation": "kdb 분석 결과를 파일로 저장합니다"}
    ],
    "related_commands": ["crash", "savecore", "sysdumpdev", "dmpfmt"],
    "common_errors": [
        {"error": "kdb: cannot open dump file", "cause": "덤프 파일이 존재하지 않거나 접근 권한이 없습니다", "solution": "파일 경로와 권한을 확인하세요"},
        {"error": "Symbol table not found", "cause": "커널 심볼 파일이 없습니다", "solution": "-n 옵션으로 올바른 심볼 파일 경로를 지정하세요"}
    ],
    "tips": "kdb는 매우 강력하지만 사용법이 복잡합니다. IBM Knowledge Center의 kdb 가이드를 참조하여 주요 하위 명령을 숙지하세요. 라이브 커널 분석 시 시스템에 영향을 줄 수 있으므로 주의하세요.",
    "see_also": ["crash(1)", "savecore(1)", "sysdumpdev(1)"],
    "danger_level": "caution",
    "requires_root": True
})

commands.append({
    "name": "lscores",
    "synopsis": "lscores [-l] [-v] [-d Directory]",
    "description": "lscores 명령은 시스템에 저장된 코어 덤프 파일을 나열하고 관리하는 도구입니다. 코어 파일의 위치, 크기, 생성 시간, 관련 프로세스 정보를 표시합니다.\n\n애플리케이션 크래시로 생성된 코어 파일을 추적하고 관리하는 데 사용합니다. 불필요한 코어 파일을 식별하여 디스크 공간을 회수할 수 있습니다.\n\n정기적으로 lscores를 실행하여 비정상적으로 자주 크래시하는 애플리케이션을 식별하고, 코어 파일 기반의 디버깅 작업을 계획하는 데 활용됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-l", "description": "코어 파일의 상세 정보를 표시합니다"},
        {"flag": "-v", "description": "상세 모드로 코어 파일 정보를 출력합니다"},
        {"flag": "-d Directory", "description": "특정 디렉터리의 코어 파일만 검색합니다"},
        {"flag": "-p ProcessName", "description": "특정 프로세스의 코어 파일만 표시합니다"},
        {"flag": "-s", "description": "크기별로 정렬하여 표시합니다"}
    ],
    "examples": [
        {"title": "코어 파일 목록 확인", "command": "lscores -l", "explanation": "시스템에 있는 모든 코어 덤프 파일의 상세 목록을 표시합니다"},
        {"title": "특정 디렉터리 검색", "command": "lscores -d /var/cores", "explanation": "/var/cores 디렉터리의 코어 파일만 검색합니다"},
        {"title": "크기별 정렬", "command": "lscores -l -s", "explanation": "코어 파일을 크기 순으로 정렬하여 표시합니다"}
    ],
    "related_commands": ["coredump", "chcore", "dbx"],
    "common_errors": [
        {"error": "No core files found", "cause": "지정된 위치에 코어 파일이 없습니다", "solution": "코어 덤프 디렉터리 설정을 확인하세요"},
        {"error": "Permission denied", "cause": "디렉터리 접근 권한이 없습니다", "solution": "root 권한으로 실행하세요"}
    ],
    "tips": "대용량 코어 파일은 디스크 공간을 빠르게 소모하므로, 분석 완료 후 불필요한 코어 파일은 정기적으로 삭제하세요.",
    "see_also": ["coredump(1)", "chcore(1)", "dbx(1)"],
    "danger_level": "safe",
    "requires_root": False
})

commands.append({
    "name": "lsdump",
    "synopsis": "lsdump [-l] [-v] [-d Device]",
    "description": "lsdump 명령은 시스템 덤프 장치의 구성 정보를 조회하는 도구입니다. 주 덤프 장치, 보조 덤프 장치의 설정 상태, 크기, 마지막 덤프 정보 등을 확인합니다.\n\n시스템 덤프 환경을 점검하거나, 마지막으로 수집된 덤프의 상태를 확인할 때 사용합니다. 덤프 장치의 사용률과 가용 공간도 확인할 수 있습니다.\n\n장애 대응 절차의 첫 단계로 덤프 장치 상태를 확인하고, 덤프가 올바르게 수집되었는지 검증하는 데 활용됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-l", "description": "상세 덤프 장치 정보를 표시합니다"},
        {"flag": "-v", "description": "추가 상세 정보를 출력합니다"},
        {"flag": "-d Device", "description": "특정 덤프 장치의 정보만 조회합니다"},
        {"flag": "-p", "description": "주 덤프 장치 정보만 표시합니다"},
        {"flag": "-s", "description": "보조 덤프 장치 정보만 표시합니다"}
    ],
    "examples": [
        {"title": "덤프 장치 정보 확인", "command": "lsdump -l", "explanation": "모든 덤프 장치의 상세 구성 정보를 표시합니다"},
        {"title": "주 덤프 장치 확인", "command": "lsdump -p", "explanation": "주 덤프 장치의 설정과 상태를 확인합니다"},
        {"title": "보조 덤프 장치 확인", "command": "lsdump -s -v", "explanation": "보조 덤프 장치의 상세 정보를 출력합니다"}
    ],
    "related_commands": ["sysdumpdev", "mkdump", "chdump", "dumpcheck"],
    "common_errors": [
        {"error": "No dump device configured", "cause": "시스템에 덤프 장치가 구성되지 않았습니다", "solution": "sysdumpdev로 덤프 장치를 구성하세요"},
        {"error": "Cannot access dump device", "cause": "덤프 장치에 접근할 수 없습니다", "solution": "장치 상태를 확인하고 root 권한으로 실행하세요"}
    ],
    "tips": "시스템 설치 후 lsdump -l로 덤프 장치가 올바르게 구성되었는지 반드시 확인하세요. 덤프 장치가 없으면 시스템 장애 시 분석 자료를 확보할 수 없습니다.",
    "see_also": ["sysdumpdev(1)", "mkdump(1)", "chdump(1)"],
    "danger_level": "safe",
    "requires_root": False
})

commands.append({
    "name": "lserr",
    "synopsis": "lserr [-a] [-d Class] [-s StartDate] [-e EndDate]",
    "description": "lserr 명령은 오류 로그를 조회하는 도구로, errpt와 유사한 기능을 제공합니다. 오류 로그의 요약 및 상세 정보를 다양한 필터링 조건으로 조회할 수 있습니다.\n\n시스템 오류 이벤트를 빠르게 검색하고 분석하는 데 사용됩니다. 오류 클래스, 날짜, 리소스 등 다양한 기준으로 필터링이 가능합니다.\n\nerrpt의 대안적 인터페이스로, 특정 관리 도구나 스크립트에서 오류 로그에 접근할 때 활용됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-a", "description": "상세 오류 정보를 표시합니다"},
        {"flag": "-d Class", "description": "오류 클래스를 필터링합니다"},
        {"flag": "-s StartDate", "description": "시작 날짜를 지정합니다"},
        {"flag": "-e EndDate", "description": "종료 날짜를 지정합니다"},
        {"flag": "-N Resource", "description": "특정 리소스의 오류만 조회합니다"}
    ],
    "examples": [
        {"title": "오류 로그 조회", "command": "lserr -a", "explanation": "모든 오류 로그를 상세 모드로 조회합니다"},
        {"title": "하드웨어 오류 조회", "command": "lserr -d H", "explanation": "하드웨어 관련 오류만 필터링하여 표시합니다"},
        {"title": "기간별 오류 조회", "command": "lserr -s 0301000026 -e 0308000026", "explanation": "2026년 3월 1일부터 8일까지의 오류를 조회합니다"}
    ],
    "related_commands": ["errpt", "errclear", "errdemon"],
    "common_errors": [
        {"error": "No error entries found", "cause": "지정된 조건에 맞는 오류가 없습니다", "solution": "필터 조건을 완화하거나 날짜 범위를 넓히세요"},
        {"error": "Error log not accessible", "cause": "오류 로그 파일에 접근할 수 없습니다", "solution": "errdemon 상태를 확인하고 root 권한으로 실행하세요"}
    ],
    "tips": "lserr는 errpt와 기능이 유사하지만 출력 형식이 다를 수 있습니다. 장애 분석 시 두 도구를 모두 활용하면 더 포괄적인 분석이 가능합니다.",
    "see_also": ["errpt(1)", "errclear(1)", "errdemon(1)"],
    "danger_level": "safe",
    "requires_root": False
})

commands.append({
    "name": "mkdump",
    "synopsis": "mkdump [-d Device] [-p] [-s] [-P]",
    "description": "mkdump 명령은 시스템 덤프 장치를 생성하고 구성하는 도구입니다. 새로운 덤프 논리 볼륨을 생성하거나 기존 장치를 덤프 장치로 지정합니다.\n\n시스템 설치 후 덤프 장치를 구성하거나, 메모리 증설에 따라 더 큰 덤프 장치를 생성할 때 사용합니다. 주 덤프 장치와 보조 덤프 장치를 각각 설정할 수 있습니다.\n\n적절한 덤프 장치 구성은 시스템 장애 분석의 기본 조건이므로, 시스템 구축 시 반드시 수행해야 하는 작업입니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-d Device", "description": "덤프 장치로 사용할 논리 볼륨을 지정합니다"},
        {"flag": "-p", "description": "주 덤프 장치를 생성합니다"},
        {"flag": "-s", "description": "보조 덤프 장치를 생성합니다"},
        {"flag": "-P", "description": "영구적으로 설정합니다"},
        {"flag": "-S Size", "description": "덤프 장치의 크기를 지정합니다"}
    ],
    "examples": [
        {"title": "주 덤프 장치 생성", "command": "mkdump -p -d /dev/dumplv", "explanation": "/dev/dumplv를 주 덤프 장치로 생성합니다"},
        {"title": "보조 덤프 장치 설정", "command": "mkdump -s -d /dev/dumplv2", "explanation": "보조 덤프 장치를 생성하여 장애 복구 능력을 강화합니다"},
        {"title": "영구 설정", "command": "mkdump -P -p -d /dev/lg_dumplv", "explanation": "재부팅 후에도 유지되는 주 덤프 장치를 영구적으로 생성합니다"}
    ],
    "related_commands": ["sysdumpdev", "chdump", "lsdump", "rmdump"],
    "common_errors": [
        {"error": "Device already configured as dump", "cause": "지정된 장치가 이미 덤프 장치로 구성되어 있습니다", "solution": "rmdump로 기존 설정을 제거한 후 다시 생성하세요"},
        {"error": "Logical volume too small", "cause": "논리 볼륨의 크기가 최소 요구 사항보다 작습니다", "solution": "extendlv로 논리 볼륨을 확장하세요"}
    ],
    "tips": "덤프 장치 크기는 시스템 물리 메모리의 크기 이상으로 설정하는 것을 권장합니다. 펌웨어 지원 덤프를 사용하면 더 효율적인 덤프가 가능합니다.",
    "see_also": ["sysdumpdev(1)", "chdump(1)", "lsdump(1)"],
    "danger_level": "caution",
    "requires_root": True
})

commands.append({
    "name": "mkerr",
    "synopsis": "mkerr [-f FileName] [-c Class] [-t Type]",
    "description": "mkerr 명령은 새로운 오류 레코드 템플릿을 생성하는 도구입니다. 커스텀 오류 정의를 만들어 AIX 오류 로깅 시스템에 통합할 수 있습니다.\n\n자체 개발한 소프트웨어나 드라이버의 오류를 AIX 오류 로그에 기록할 수 있도록 오류 템플릿을 정의합니다. 오류 클래스, 유형, 설명, 권장 조치 등을 포함합니다.\n\n소프트웨어 개발 과정에서 오류 로깅을 표준화하고, 운영 팀이 일관된 방식으로 오류를 모니터링할 수 있도록 합니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-f FileName", "description": "오류 템플릿 정의 파일을 지정합니다"},
        {"flag": "-c Class", "description": "오류 클래스를 지정합니다 (H, S, O, U)"},
        {"flag": "-t Type", "description": "오류 유형을 지정합니다 (PERM, TEMP, PERF, INFO)"},
        {"flag": "-l Label", "description": "오류 레이블을 지정합니다"},
        {"flag": "-d Description", "description": "오류 설명을 지정합니다"}
    ],
    "examples": [
        {"title": "오류 템플릿 생성", "command": "mkerr -f /tmp/myapp_err.add", "explanation": "파일에 정의된 오류 템플릿을 생성합니다"},
        {"title": "소프트웨어 오류 정의", "command": "mkerr -c S -t PERM -l MYAPP_FATAL", "explanation": "영구적 소프트웨어 오류 템플릿을 생성합니다"},
        {"title": "정보성 오류 정의", "command": "mkerr -c S -t INFO -l MYAPP_INFO", "explanation": "정보성 메시지를 위한 오류 템플릿을 만듭니다"}
    ],
    "related_commands": ["errinstall", "errpt", "cherr", "rmerr"],
    "common_errors": [
        {"error": "Duplicate error label", "cause": "동일한 이름의 오류 레이블이 이미 존재합니다", "solution": "고유한 레이블 이름을 사용하세요"},
        {"error": "Invalid error class", "cause": "지원되지 않는 오류 클래스를 지정했습니다", "solution": "H, S, O, U 중 하나를 사용하세요"}
    ],
    "tips": "커스텀 오류 레이블은 애플리케이션 이름을 접두어로 사용하여 시스템 오류와 쉽게 구분되도록 하세요.",
    "see_also": ["errinstall(1)", "errpt(1)", "cherr(1)"],
    "danger_level": "safe",
    "requires_root": True
})

commands.append({
    "name": "platdump",
    "synopsis": "platdump [-l] [-s] [-d Device] [-v]",
    "description": "platdump 명령은 플랫폼 수준의 덤프를 수집하는 도구입니다. 하이퍼바이저나 플랫폼 펌웨어 수준의 정보를 캡처하여 시스템 전체의 문제를 진단합니다.\n\n일반적인 AIX 시스템 덤프로는 파악할 수 없는 플랫폼 수준의 문제를 진단할 때 사용합니다. LPAR 환경에서 하이퍼바이저 관련 문제를 분석하는 데 특히 유용합니다.\n\nIBM 서비스 엔지니어가 고급 장애 분석 시 요청하는 경우가 많으며, Power 시스템의 플랫폼 진단에 활용됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-l", "description": "플랫폼 덤프 목록을 표시합니다"},
        {"flag": "-s", "description": "플랫폼 덤프를 시작합니다"},
        {"flag": "-d Device", "description": "덤프 저장 장치를 지정합니다"},
        {"flag": "-v", "description": "상세 정보를 출력합니다"},
        {"flag": "-c", "description": "플랫폼 덤프를 복사합니다"}
    ],
    "examples": [
        {"title": "플랫폼 덤프 목록", "command": "platdump -l", "explanation": "수집된 플랫폼 덤프의 목록을 표시합니다"},
        {"title": "플랫폼 덤프 수집", "command": "platdump -s", "explanation": "현재 플랫폼 상태의 덤프를 수집합니다"},
        {"title": "덤프 복사", "command": "platdump -c -d /tmp/platdump", "explanation": "플랫폼 덤프를 지정된 위치로 복사합니다"}
    ],
    "related_commands": ["sysdumpdev", "snap", "kdb"],
    "common_errors": [
        {"error": "Platform dump not supported", "cause": "현재 하드웨어가 플랫폼 덤프를 지원하지 않습니다", "solution": "Power 시스템의 펌웨어 버전을 확인하세요"},
        {"error": "Insufficient privileges", "cause": "플랫폼 덤프 수집 권한이 없습니다", "solution": "root 권한과 적절한 LPAR 권한이 필요합니다"}
    ],
    "tips": "플랫폼 덤프는 IBM 서비스팀의 요청에 따라 수집하는 것이 일반적입니다. 수집된 덤프는 IBM ECuRep을 통해 전송할 수 있습니다.",
    "see_also": ["sysdumpdev(1)", "snap(1)", "lparstat(1)"],
    "danger_level": "caution",
    "requires_root": True
})

commands.append({
    "name": "rasassist",
    "synopsis": "rasassist [-a] [-l] [-d Device] [-v]",
    "description": "rasassist 명령은 RAS(Reliability, Availability, Serviceability) 정보를 수집하고 분석하는 자동화 진단 도구입니다. 시스템의 오류 로그, 덤프 정보, 구성 데이터를 종합적으로 분석합니다.\n\n시스템 문제 발생 시 관련 진단 정보를 자동으로 수집하고 분석하여 문제의 원인과 해결 방안을 제시합니다. IBM 전자 서비스와 연동하여 자동 서비스 요청도 가능합니다.\n\n복잡한 장애 분석을 자동화하고, 시스템 관리자의 진단 부담을 줄여주는 지능형 진단 도구입니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-a", "description": "전체 RAS 분석을 수행합니다"},
        {"flag": "-l", "description": "사용 가능한 분석 모듈을 나열합니다"},
        {"flag": "-d Device", "description": "특정 장치에 대한 RAS 분석을 수행합니다"},
        {"flag": "-v", "description": "상세 분석 결과를 출력합니다"},
        {"flag": "-o OutputFile", "description": "분석 결과를 파일로 저장합니다"}
    ],
    "examples": [
        {"title": "전체 RAS 분석", "command": "rasassist -a", "explanation": "시스템 전체에 대한 RAS 분석을 수행합니다"},
        {"title": "특정 장치 분석", "command": "rasassist -d hdisk0", "explanation": "hdisk0 장치에 대한 RAS 진단 분석을 수행합니다"},
        {"title": "결과 파일 저장", "command": "rasassist -a -o /tmp/ras_report.txt", "explanation": "전체 RAS 분석 결과를 파일로 저장합니다"}
    ],
    "related_commands": ["errpt", "snap", "diagmenu"],
    "common_errors": [
        {"error": "RAS analysis module not available", "cause": "필요한 분석 모듈이 설치되지 않았습니다", "solution": "bos.rte.diag 패키지가 설치되어 있는지 확인하세요"},
        {"error": "Insufficient data for analysis", "cause": "분석에 필요한 데이터가 부족합니다", "solution": "오류 로그가 정상적으로 기록되고 있는지 확인하세요"}
    ],
    "tips": "rasassist는 IBM 전자 서비스(Electronic Service Agent)와 연동하면 자동으로 PMR을 생성하고 진단 데이터를 전송할 수 있어 서비스 대응 시간을 단축합니다.",
    "see_also": ["errpt(1)", "snap(1)", "diagmenu(1)"],
    "danger_level": "safe",
    "requires_root": True
})

commands.append({
    "name": "rmdump",
    "synopsis": "rmdump [-p] [-s] [-P]",
    "description": "rmdump 명령은 시스템 덤프 장치 구성을 제거하는 도구입니다. 주 덤프 장치나 보조 덤프 장치의 설정을 해제합니다.\n\n덤프 장치를 재구성하거나, 덤프 논리 볼륨을 다른 용도로 사용하기 위해 기존 덤프 설정을 제거할 때 사용합니다.\n\n덤프 장치를 제거하면 시스템 장애 시 덤프가 수집되지 않으므로, 제거 전에 반드시 대체 덤프 장치를 먼저 구성해야 합니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-p", "description": "주 덤프 장치 설정을 제거합니다"},
        {"flag": "-s", "description": "보조 덤프 장치 설정을 제거합니다"},
        {"flag": "-P", "description": "영구적으로 설정을 제거합니다"},
        {"flag": "-f", "description": "확인 없이 강제 제거합니다"},
        {"flag": "-q", "description": "조용한 모드로 실행합니다"}
    ],
    "examples": [
        {"title": "보조 덤프 장치 제거", "command": "rmdump -s", "explanation": "보조 덤프 장치 설정을 제거합니다"},
        {"title": "영구적 제거", "command": "rmdump -P -s", "explanation": "보조 덤프 장치를 영구적으로 제거하여 재부팅 후에도 유지됩니다"},
        {"title": "강제 제거", "command": "rmdump -f -p", "explanation": "확인 프롬프트 없이 주 덤프 장치를 제거합니다"}
    ],
    "related_commands": ["mkdump", "sysdumpdev", "chdump", "lsdump"],
    "common_errors": [
        {"error": "Cannot remove primary dump device", "cause": "주 덤프 장치를 제거하면 시스템에 덤프 장치가 없게 됩니다", "solution": "보조 덤프 장치를 먼저 구성하거나 다른 주 덤프 장치를 설정하세요"},
        {"error": "Dump device not configured", "cause": "제거할 덤프 장치가 구성되어 있지 않습니다", "solution": "lsdump로 현재 덤프 장치 구성을 확인하세요"}
    ],
    "tips": "주 덤프 장치를 제거하기 전에 반드시 대체 덤프 장치를 먼저 구성하세요. 덤프 장치 없이 시스템을 운영하면 장애 분석이 불가능합니다.",
    "see_also": ["mkdump(1)", "sysdumpdev(1)", "lsdump(1)"],
    "danger_level": "dangerous",
    "requires_root": True
})

commands.append({
    "name": "rmerr",
    "synopsis": "rmerr [-d ErrorID] [-l Label] [-f]",
    "description": "rmerr 명령은 오류 레코드 템플릿을 시스템에서 제거하는 도구입니다. errinstall이나 mkerr로 설치된 커스텀 오류 템플릿을 삭제합니다.\n\n더 이상 사용하지 않는 소프트웨어나 드라이버의 오류 템플릿을 정리할 때 사용합니다. 시스템 기본 오류 템플릿은 제거하지 않는 것이 좋습니다.\n\n소프트웨어 제거 시 관련 오류 템플릿도 함께 정리하여 시스템을 깨끗하게 유지하는 데 활용됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-d ErrorID", "description": "제거할 오류 ID를 지정합니다"},
        {"flag": "-l Label", "description": "제거할 오류 레이블을 지정합니다"},
        {"flag": "-f", "description": "확인 없이 강제 제거합니다"},
        {"flag": "-q", "description": "조용한 모드로 실행합니다"},
        {"flag": "-a", "description": "관련된 모든 템플릿을 함께 제거합니다"}
    ],
    "examples": [
        {"title": "오류 템플릿 제거", "command": "rmerr -l MYAPP_FATAL", "explanation": "MYAPP_FATAL 레이블의 오류 템플릿을 제거합니다"},
        {"title": "ID로 템플릿 제거", "command": "rmerr -d AA1B2C3D", "explanation": "지정된 오류 ID의 템플릿을 제거합니다"},
        {"title": "강제 제거", "command": "rmerr -f -l MYAPP_INFO", "explanation": "확인 없이 오류 템플릿을 즉시 제거합니다"}
    ],
    "related_commands": ["mkerr", "errinstall", "errpt"],
    "common_errors": [
        {"error": "Error template not found", "cause": "지정된 오류 템플릿이 존재하지 않습니다", "solution": "errpt -t로 설치된 템플릿 목록을 확인하세요"},
        {"error": "Cannot remove system template", "cause": "시스템 기본 오류 템플릿은 제거할 수 없습니다", "solution": "커스텀 템플릿만 제거 가능합니다"}
    ],
    "tips": "시스템 기본 오류 템플릿을 실수로 제거하면 해당 오류의 로깅이 중단되므로, 제거 전에 해당 템플릿이 커스텀인지 확인하세요.",
    "see_also": ["mkerr(1)", "errinstall(1)", "errpt(1)"],
    "danger_level": "caution",
    "requires_root": True
})

commands.append({
    "name": "savecore",
    "synopsis": "savecore [-d Directory] [-c] [-f] [-v]",
    "description": "savecore 명령은 시스템 덤프를 덤프 장치에서 파일시스템으로 복사하는 도구입니다. 시스템 크래시 후 덤프 장치에 저장된 덤프를 안전한 위치에 보존합니다.\n\n시스템이 크래시 후 재부팅되면 덤프 장치의 내용이 덮어쓰여질 수 있으므로, 재부팅 직후 savecore를 실행하여 덤프를 보존하는 것이 중요합니다.\n\n일반적으로 시스템 부팅 시 자동으로 실행되지만, 수동으로 실행하여 덤프 저장 위치를 지정하거나 추가 복사본을 만들 수도 있습니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-d Directory", "description": "덤프를 저장할 디렉터리를 지정합니다"},
        {"flag": "-c", "description": "덤프를 압축하여 저장합니다"},
        {"flag": "-f", "description": "기존 파일을 덮어씁니다"},
        {"flag": "-v", "description": "상세 정보를 출력합니다"},
        {"flag": "-p", "description": "주 덤프 장치에서만 복사합니다"}
    ],
    "examples": [
        {"title": "덤프 저장", "command": "savecore -d /var/adm/ras", "explanation": "덤프 장치의 내용을 /var/adm/ras 디렉터리에 저장합니다"},
        {"title": "압축 저장", "command": "savecore -c -d /tmp/dumps", "explanation": "덤프를 압축하여 /tmp/dumps에 저장합니다"},
        {"title": "상세 모드 저장", "command": "savecore -v -d /var/adm/ras", "explanation": "덤프 저장 과정의 상세 정보를 출력하면서 저장합니다"}
    ],
    "related_commands": ["sysdumpdev", "crash", "kdb", "dmpfmt"],
    "common_errors": [
        {"error": "No dump found on device", "cause": "덤프 장치에 저장된 덤프가 없습니다", "solution": "시스템이 크래시된 적이 없거나 이미 저장되었습니다"},
        {"error": "Insufficient space in directory", "cause": "덤프 저장 디렉터리에 충분한 공간이 없습니다", "solution": "충분한 여유 공간이 있는 디렉터리를 지정하세요"}
    ],
    "tips": "시스템 크래시 후 재부팅 시 가장 먼저 savecore로 덤프를 보존하세요. 덤프 파일은 대용량이므로 충분한 디스크 공간을 확보해야 합니다. -c 옵션으로 압축하면 공간을 절약할 수 있습니다.",
    "see_also": ["sysdumpdev(1)", "crash(1)", "kdb(1)"],
    "danger_level": "safe",
    "requires_root": True
})

commands.append({
    "name": "smtctl",
    "synopsis": "smtctl [-m on|off] [-w boot|now] [-t SMTValue]",
    "description": "smtctl 명령은 SMT(Simultaneous Multi-Threading) 설정을 관리하는 진단 및 성능 도구입니다. Power 프로세서의 SMT 기능을 활성화, 비활성화하거나 SMT 수준을 조정합니다.\n\nCPU 성능 튜닝 시 SMT 설정을 조정하여 워크로드에 최적화된 프로세서 구성을 만들 수 있습니다. SMT를 비활성화하면 스레드당 성능이 향상되고, 활성화하면 처리량이 증가합니다.\n\n특정 워크로드에서 SMT 설정에 따른 성능 차이를 테스트하거나, 특정 애플리케이션의 라이선스 요구 사항에 맞춰 SMT를 조정할 때 사용됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-m on|off", "description": "SMT를 활성화 또는 비활성화합니다"},
        {"flag": "-w boot|now", "description": "변경 적용 시점을 지정합니다 (boot: 다음 부팅, now: 즉시)"},
        {"flag": "-t SMTValue", "description": "SMT 수준을 지정합니다 (1, 2, 4, 8)"},
        {"flag": "-s", "description": "현재 SMT 설정을 표시합니다"},
        {"flag": "-v", "description": "상세 정보를 출력합니다"}
    ],
    "examples": [
        {"title": "SMT 상태 확인", "command": "smtctl", "explanation": "현재 SMT 설정 상태와 활성 스레드 수를 표시합니다"},
        {"title": "SMT 비활성화", "command": "smtctl -m off -w now", "explanation": "SMT를 즉시 비활성화하여 코어당 하나의 스레드만 사용합니다"},
        {"title": "SMT 수준 변경", "command": "smtctl -t 4 -w now", "explanation": "SMT 수준을 4로 설정하여 코어당 4개 스레드를 활성화합니다"}
    ],
    "related_commands": ["bindprocessor", "lparstat", "mpstat"],
    "common_errors": [
        {"error": "SMT is not supported", "cause": "현재 프로세서가 SMT를 지원하지 않습니다", "solution": "Power7 이상의 프로세서에서만 SMT가 지원됩니다"},
        {"error": "Invalid SMT value", "cause": "지원되지 않는 SMT 수준을 지정했습니다", "solution": "프로세서가 지원하는 SMT 수준 (1, 2, 4, 8)을 확인하세요"}
    ],
    "tips": "SMT 변경 시 -w now 대신 -w boot를 사용하면 재부팅 후에 적용되어 더 안전합니다. 성능 테스트 시에는 SMT on/off 양쪽을 모두 테스트하여 워크로드에 최적인 설정을 찾으세요.",
    "see_also": ["bindprocessor(1)", "lparstat(1)", "mpstat(1)"],
    "danger_level": "caution",
    "requires_root": True
})

commands.append({
    "name": "snap",
    "synopsis": "snap [-a] [-c] [-g] [-o OutputFile] [-e] [-r]",
    "description": "snap 명령은 시스템 구성 정보와 진단 데이터를 수집하여 압축 파일로 생성하는 도구입니다. IBM 서비스 지원 요청 시 필수적으로 제출해야 하는 시스템 정보를 자동으로 수집합니다.\n\n오류 로그, 시스템 구성, 네트워크 설정, 커널 파라미터, 성능 데이터 등 시스템의 전반적인 상태를 한 번에 캡처합니다. 수집된 데이터는 /tmp/ibmsupt 디렉터리에 저장됩니다.\n\nIBM PMR 제출, 장애 분석, 시스템 감사 등에 필수적인 도구로, 모든 AIX 시스템 관리자가 숙지해야 하는 핵심 명령입니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-a", "description": "모든 시스템 정보를 수집합니다"},
        {"flag": "-c", "description": "이전 snap 데이터를 삭제하고 새로 수집합니다"},
        {"flag": "-g", "description": "일반 시스템 정보를 수집합니다"},
        {"flag": "-o OutputFile", "description": "출력 파일 이름을 지정합니다"},
        {"flag": "-e", "description": "오류 로그 정보를 수집합니다"}
    ],
    "examples": [
        {"title": "전체 시스템 정보 수집", "command": "snap -a -c", "explanation": "이전 데이터를 삭제하고 모든 시스템 정보를 새로 수집합니다"},
        {"title": "일반 정보만 수집", "command": "snap -g", "explanation": "기본적인 시스템 구성 정보만 수집합니다"},
        {"title": "오류 로그 수집", "command": "snap -e", "explanation": "오류 로그 관련 정보만 수집합니다"}
    ],
    "related_commands": ["errpt", "prtconf", "lscfg", "snapbug"],
    "common_errors": [
        {"error": "Insufficient space in /tmp", "cause": "/tmp 파일시스템에 충분한 공간이 없습니다", "solution": "/tmp를 확장하거나 불필요한 파일을 삭제하세요"},
        {"error": "snap: permission denied", "cause": "root 권한이 없습니다", "solution": "root 사용자로 실행하세요"}
    ],
    "tips": "snap -a는 대용량 데이터를 수집하므로 /tmp에 최소 500MB의 여유 공간을 확보하세요. IBM 서비스 요청 시 snap -a -c 출력물을 ECuRep으로 전송하면 됩니다.",
    "see_also": ["errpt(1)", "prtconf(1)", "snapbug(1)"],
    "danger_level": "safe",
    "requires_root": True
})

commands.append({
    "name": "snapbug",
    "synopsis": "snapbug [-o OutputFile] [-d DumpFile]",
    "description": "snapbug 명령은 시스템 버그 보고에 필요한 정보를 수집하는 도구입니다. snap보다 더 포괄적인 디버깅 정보를 수집하여 소프트웨어 버그 분석에 활용합니다.\n\nAIX 커널이나 시스템 소프트웨어의 버그를 보고할 때 필요한 상세 정보를 자동으로 수집합니다. 덤프 파일, 커널 모듈 정보, 심볼 테이블 등을 포함합니다.\n\nIBM APAR(Authorized Program Analysis Report) 제출 시 요구되는 데이터를 수집하는 표준 도구입니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-o OutputFile", "description": "출력 파일을 지정합니다"},
        {"flag": "-d DumpFile", "description": "관련 덤프 파일을 포함합니다"},
        {"flag": "-v", "description": "상세 수집 정보를 출력합니다"},
        {"flag": "-c", "description": "이전 수집 데이터를 삭제하고 새로 수집합니다"},
        {"flag": "-k", "description": "커널 관련 정보만 수집합니다"}
    ],
    "examples": [
        {"title": "버그 정보 수집", "command": "snapbug", "explanation": "시스템 버그 보고에 필요한 모든 정보를 수집합니다"},
        {"title": "덤프 포함 수집", "command": "snapbug -d /var/adm/ras/vmcore.0", "explanation": "시스템 덤프 파일을 포함하여 버그 보고 정보를 수집합니다"},
        {"title": "커널 정보 수집", "command": "snapbug -k", "explanation": "커널 관련 정보만 선별적으로 수집합니다"}
    ],
    "related_commands": ["snap", "errpt", "crash"],
    "common_errors": [
        {"error": "Insufficient disk space", "cause": "수집 데이터 저장에 충분한 디스크 공간이 없습니다", "solution": "디스크 공간을 확보한 후 다시 실행하세요"},
        {"error": "Dump file not found", "cause": "지정된 덤프 파일이 존재하지 않습니다", "solution": "올바른 덤프 파일 경로를 지정하세요"}
    ],
    "tips": "snapbug는 대용량 데이터를 수집하므로 충분한 디스크 공간(최소 1GB)을 확보하세요. IBM APAR 제출 시 snapbug 출력을 함께 전송하면 버그 분석이 빨라집니다.",
    "see_also": ["snap(1)", "errpt(1)", "crash(1)"],
    "danger_level": "safe",
    "requires_root": True
})

commands.append({
    "name": "snapcore",
    "synopsis": "snapcore CoreFile ExecutableFile [-d Directory]",
    "description": "snapcore 명령은 코어 덤프 파일과 관련 라이브러리를 분석에 필요한 형태로 수집하는 도구입니다. 코어 파일, 실행 파일, 공유 라이브러리를 함께 패키징합니다.\n\n애플리케이션 크래시 분석을 위해 코어 파일과 함께 필요한 모든 바이너리를 수집합니다. 다른 시스템에서 디버깅을 수행할 때 필요한 모든 파일을 포함합니다.\n\nIBM 서비스팀이나 애플리케이션 개발자에게 코어 덤프 분석 자료를 전달할 때, 모든 필요한 파일을 빠짐없이 수집하는 데 유용합니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "CoreFile", "description": "수집할 코어 덤프 파일의 경로를 지정합니다"},
        {"flag": "ExecutableFile", "description": "코어 파일을 생성한 실행 파일의 경로를 지정합니다"},
        {"flag": "-d Directory", "description": "수집된 파일을 저장할 디렉터리를 지정합니다"},
        {"flag": "-v", "description": "상세 수집 정보를 출력합니다"},
        {"flag": "-c", "description": "수집 파일을 압축합니다"}
    ],
    "examples": [
        {"title": "코어 파일 수집", "command": "snapcore /var/cores/core.12345 /usr/bin/myapp", "explanation": "myapp의 코어 덤프와 관련 라이브러리를 수집합니다"},
        {"title": "지정 디렉터리에 저장", "command": "snapcore /var/cores/core.12345 /usr/bin/myapp -d /tmp/coredump_pkg", "explanation": "수집된 파일을 /tmp/coredump_pkg에 저장합니다"},
        {"title": "상세 모드 수집", "command": "snapcore -v /var/cores/core.12345 /usr/bin/myapp", "explanation": "수집 과정의 상세 정보를 출력하면서 코어 파일을 수집합니다"}
    ],
    "related_commands": ["coredump", "dbx", "snap", "lscores"],
    "common_errors": [
        {"error": "Core file does not match executable", "cause": "코어 파일과 실행 파일이 일치하지 않습니다", "solution": "코어 파일을 생성한 정확한 실행 파일 경로를 지정하세요"},
        {"error": "Shared library not found", "cause": "코어 파일이 참조하는 공유 라이브러리를 찾을 수 없습니다", "solution": "라이브러리가 원래 경로에 존재하는지 확인하세요"}
    ],
    "tips": "snapcore로 수집한 패키지에는 디버깅에 필요한 모든 파일이 포함되므로, 다른 시스템에서도 코어 분석이 가능합니다. dbx나 gdb로 원격 분석 시 매우 유용합니다.",
    "see_also": ["coredump(1)", "dbx(1)", "snap(1)"],
    "danger_level": "safe",
    "requires_root": False
})

commands.append({
    "name": "snapfix",
    "synopsis": "snapfix [-a] [-o OutputFile] [-v]",
    "description": "snapfix 명령은 시스템에 적용된 패치(fix) 정보를 수집하는 도구입니다. 설치된 패치 목록, 버전 정보, 패치 적용 이력 등을 체계적으로 수집합니다.\n\n시스템의 패치 수준을 파악하고 IBM 서비스 요청 시 패치 정보를 제공할 때 사용합니다. 특정 문제가 이미 패치로 해결되었는지 확인하는 데도 유용합니다.\n\n시스템 감사나 보안 점검 시 패치 적용 상태를 확인하고, 누락된 보안 패치를 식별하는 데 활용됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-a", "description": "모든 패치 정보를 수집합니다"},
        {"flag": "-o OutputFile", "description": "출력 파일을 지정합니다"},
        {"flag": "-v", "description": "상세 패치 정보를 출력합니다"},
        {"flag": "-s", "description": "보안 패치만 수집합니다"},
        {"flag": "-c", "description": "이전 데이터를 삭제하고 새로 수집합니다"}
    ],
    "examples": [
        {"title": "패치 정보 수집", "command": "snapfix -a", "explanation": "시스템에 적용된 모든 패치 정보를 수집합니다"},
        {"title": "보안 패치 확인", "command": "snapfix -s", "explanation": "적용된 보안 패치 정보만 수집합니다"},
        {"title": "파일로 저장", "command": "snapfix -a -o /tmp/fix_report.txt", "explanation": "패치 정보를 파일로 저장합니다"}
    ],
    "related_commands": ["instfix", "oslevel", "snap", "lslpp"],
    "common_errors": [
        {"error": "Unable to gather fix information", "cause": "설치 데이터베이스에 접근할 수 없습니다", "solution": "root 권한으로 실행하고 /usr/lib/objrepos가 접근 가능한지 확인하세요"},
        {"error": "Insufficient space", "cause": "출력 저장에 공간이 부족합니다", "solution": "출력 경로의 디스크 공간을 확보하세요"}
    ],
    "tips": "IBM 서비스 요청 시 snapfix -a 출력을 함께 제출하면 지원팀이 시스템의 패치 수준을 빠르게 파악할 수 있습니다.",
    "see_also": ["instfix(1)", "oslevel(1)", "snap(1)"],
    "danger_level": "safe",
    "requires_root": True
})

commands.append({
    "name": "sysdumpdev",
    "synopsis": "sysdumpdev [-p Device] [-s Device] [-l] [-e] [-L]",
    "description": "sysdumpdev 명령은 시스템 덤프 장치를 구성하고 관리하는 핵심 도구입니다. 주 덤프 장치, 보조 덤프 장치의 설정, 덤프 압축, 강제 덤프 키 시퀀스 등을 관리합니다.\n\n시스템 크래시 시 메모리 덤프가 저장될 장치를 설정하는 가장 중요한 도구입니다. 덤프의 품질과 완전성은 이 명령의 올바른 설정에 의존합니다.\n\nAIX 시스템 구축 후 반드시 확인해야 하는 설정 항목이며, 메모리 변경, 논리 볼륨 재구성 시에도 점검이 필요합니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-p Device", "description": "주 덤프 장치를 설정합니다"},
        {"flag": "-s Device", "description": "보조 덤프 장치를 설정합니다"},
        {"flag": "-l", "description": "현재 덤프 장치 구성을 표시합니다"},
        {"flag": "-e", "description": "덤프 추정 크기를 표시합니다"},
        {"flag": "-L", "description": "대용량 덤프 지원을 활성화합니다"}
    ],
    "examples": [
        {"title": "덤프 장치 구성 확인", "command": "sysdumpdev -l", "explanation": "현재 시스템의 덤프 장치 구성을 표시합니다"},
        {"title": "주 덤프 장치 설정", "command": "sysdumpdev -p /dev/lg_dumplv", "explanation": "/dev/lg_dumplv를 주 덤프 장치로 설정합니다"},
        {"title": "덤프 크기 추정", "command": "sysdumpdev -e", "explanation": "현재 시스템 상태에서 예상되는 덤프 크기를 표시합니다"}
    ],
    "related_commands": ["mkdump", "chdump", "lsdump", "savecore"],
    "common_errors": [
        {"error": "Device is too small for a dump", "cause": "덤프 장치가 예상 덤프 크기보다 작습니다", "solution": "sysdumpdev -e로 필요 크기를 확인하고 더 큰 장치를 지정하세요"},
        {"error": "Device not found", "cause": "지정된 장치가 존재하지 않습니다", "solution": "lslv로 논리 볼륨이 존재하는지 확인하세요"}
    ],
    "tips": "sysdumpdev -l을 정기적으로 확인하여 덤프 장치가 올바르게 설정되어 있는지 검증하세요. sysdumpdev -e로 예상 덤프 크기를 확인하고 덤프 장치가 충분한 크기인지 반드시 확인하세요.",
    "see_also": ["mkdump(1)", "chdump(1)", "savecore(1)"],
    "danger_level": "caution",
    "requires_root": True
})

commands.append({
    "name": "sysdumpstart",
    "synopsis": "sysdumpstart [-p] [-s] [-t]",
    "description": "sysdumpstart 명령은 시스템 덤프를 수동으로 시작하는 도구입니다. 시스템이 응답하지 않거나 특정 문제 상태를 캡처해야 할 때 강제로 시스템 덤프를 트리거합니다.\n\n시스템이 행 상태에 빠졌지만 콘솔 접근이 가능할 때, 또는 재현하기 어려운 문제 상태를 덤프로 캡처하고 싶을 때 사용합니다.\n\n이 명령은 시스템을 중단시키고 덤프를 생성한 후 재부팅하므로, 매우 신중하게 사용해야 합니다. 운영 중인 시스템에서의 사용은 계획된 유지보수 시간에만 권장됩니다.",
    "category": "diagnostic",
    "aix_versions": ["7.2", "7.3"],
    "options": [
        {"flag": "-p", "description": "주 덤프 장치로 덤프를 시작합니다"},
        {"flag": "-s", "description": "보조 덤프 장치로 덤프를 시작합니다"},
        {"flag": "-t", "description": "전체(full) 시스템 덤프를 수행합니다"},
        {"flag": "-f", "description": "확인 없이 즉시 덤프를 시작합니다"},
        {"flag": "-l", "description": "라이브 덤프를 수행합니다 (시스템 중단 없음, AIX 7.2+)"}
    ],
    "examples": [
        {"title": "시스템 덤프 시작", "command": "sysdumpstart -p", "explanation": "주 덤프 장치로 시스템 덤프를 시작합니다. 시스템이 중단됩니다"},
        {"title": "전체 덤프", "command": "sysdumpstart -t -p", "explanation": "주 덤프 장치로 전체 메모리 덤프를 수행합니다"},
        {"title": "라이브 덤프", "command": "sysdumpstart -l", "explanation": "시스템을 중단하지 않고 라이브 덤프를 수행합니다 (AIX 7.2+)"}
    ],
    "related_commands": ["sysdumpdev", "savecore", "crash", "kdb"],
    "common_errors": [
        {"error": "No dump device configured", "cause": "덤프 장치가 구성되지 않았습니다", "solution": "sysdumpdev로 덤프 장치를 먼저 구성하세요"},
        {"error": "Dump device full", "cause": "덤프 장치에 충분한 공간이 없습니다", "solution": "덤프 장치를 확장하거나 이전 덤프를 정리하세요"}
    ],
    "tips": "sysdumpstart는 시스템을 중단시키므로 반드시 계획된 유지보수 시간에만 사용하세요. -l 옵션(라이브 덤프)은 시스템을 중단하지 않으므로 운영 중에도 사용 가능하지만, AIX 7.2 이상에서만 지원됩니다.",
    "see_also": ["sysdumpdev(1)", "savecore(1)", "crash(1)"],
    "danger_level": "dangerous",
    "requires_root": True
})

with open("/tmp/diag_part3.json", "w", encoding="utf-8") as f:
    json.dump(commands, f, ensure_ascii=False, indent=2)
print(f"Part 3: {len(commands)} commands written")
