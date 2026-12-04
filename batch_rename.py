import os            
import re           
import shutil        
import sys           

FMT_PAT = re.compile(r"^([A-Za-z0-9_-]+?)(\d+)(\.[A-Za-z0-9]+)?$")  # Compila o padrão regex uma única vez


def parse_fmt(fmt):
    match = FMT_PAT.match(fmt.strip())            
    if not match:                                 
        return None                               

    prefix = match.group(1)                      
    digits = match.group(2)                       
    fixed_ext = match.group(3)                   
    width = len(digits)                           

    return prefix, width, fixed_ext              

def list_files(dir_path, sort_by="name"):
    files = []                               

    for name in os.listdir(dir_path):             
        full_path = os.path.join(dir_path, name)  
        if os.path.isfile(full_path):             
            files.append(full_path)               

    if sort_by == "name":                         
        files.sort(key=lambda p: os.path.basename(p).lower())
    elif sort_by == "date":                       
        files.sort(key=lambda p: os.path.getctime(p))
    elif sort_by == "size":                       
        files.sort(key=lambda p: os.path.getsize(p))
    else:                                         
        raise ValueError(f"Unknown sort option: {sort_by}")

    return files                                  

def rename_batch(dir_path, fmt, sort_by="name", limit=None, backup=False):
    parsed = parse_fmt(fmt)                       
    if not parsed:                                
        print("Invalid format. Use e.g. 'File0001.jpg' or 'myfiles001'.")
        return

    prefix, width, fixed_ext = parsed             
    files = list_files(dir_path, sort_by)         

    if limit is not None:                         
        if limit < 0:                             
            print("Limit must be >= 0.")
            return
        files = files[:limit]                     

    if not files:                                 
        print("No files found.")
        return

    backup_dir = None                             
    if backup:                                    
        backup_dir = os.path.join(dir_path, "_backup")
        os.makedirs(backup_dir, exist_ok=True)    

    for idx, src in enumerate(files, start=1):    
        _, orig_ext = os.path.splitext(src)       
        ext = fixed_ext if fixed_ext else orig_ext  
        num = str(idx).zfill(width)               
        new_name = f"{prefix}{num}{ext}"          
        dst = os.path.join(dir_path, new_name)    

        if backup and backup_dir:                 
            shutil.copy2(src, os.path.join(backup_dir, os.path.basename(src)))

        if src != dst:                            
            os.rename(src, dst)                   
            print(f"{os.path.basename(src)} -> {new_name}")  

def show_help():
    print("Usage:")                                
    print("  python batch_rename.py <dir> <fmt> [-s name|date|size] [-n N] [-b]")
    print("Example:")                              
    print("  python batch_rename.py ./photos File0001.jpg -s date -n 10")


def main():
    args = sys.argv[1:]                           

    if not args or "-h" in args or "--help" in args:  
        show_help()
        sys.exit(0)

    if len(args) < 2:                             
        print("Error: provide directory and naming format.")
        show_help()
        sys.exit(1)

    dir_path = args[0]                            
    fmt = args[1]                                 
    sort_by = "name"                              
    limit = None                                 
    backup = False                               

    i = 2                                         
    while i < len(args):                         
        flag = args[i]                            

        if flag in ("-s", "--sort") and i + 1 < len(args):  
            sort_by = args[i + 1].lower()
            i += 2
        elif flag in ("-n", "--limit") and i + 1 < len(args):  
            limit = int(args[i + 1])
            i += 2
        elif flag in ("-b", "--backup"):         
            backup = True
            i += 1
        else:                                     
            print(f"Invalid or incomplete argument: {flag}")
            sys.exit(1)

    if not os.path.isdir(dir_path):             
        print(f"Error: directory '{dir_path}' does not exist.")
        sys.exit(1)

    rename_batch(                                
        dir_path=dir_path,
        fmt=fmt,
        sort_by=sort_by,
        limit=limit,
        backup=backup,
    )


if __name__ == "__main__":                       
    main()
