import json
import paramiko
from datetime import date, timedelta

# Load config
with open('config.json') as f:
    config = json.load(f)

sftp_cfg = config['sftp']
file_path = config['file_path']
file_type = config['file_type']
file_name_format = config['file_name_format']
get_yesterday = config['get_yesterday']
local_file = ""

if file_name_format == "yyyy-mm-dd":
    yesterday = date.today() - timedelta(days=1)
    local_file = yesterday.strftime("%Y-%m-%d")

local_file = local_file + file_type
remote_file = sftp_cfg['remote_path'] + local_file
local_file = file_path + local_file

# Connect and upload
transport = paramiko.Transport((sftp_cfg['host'], sftp_cfg['port']))
transport.connect(username=sftp_cfg['username'], password=sftp_cfg['password'])

sftp = paramiko.SFTPClient.from_transport(transport)
sftp.put(local_file, remote_file)
sftp.close()
transport.close()

print(f"Uploaded {local_file} to {remote_file} on {sftp_cfg['host']}")