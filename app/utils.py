from requests import get
from os.path import join


def save_netfile(url, path, name):
    """Function for save file from net
    :arg url: url to save from net
    :arg path: directory for saving
    :arg name: new file name"""

    if url is None: return None

    ext = url.split('?')[0].split('.')[-1]
    filename = join(path, f"{name}.{ext}")

    response = get(url)
    if response.status_code != 200:
        raise Exception(f"Status code: {response.status_code}")

    with open(filename, 'wb') as file:
        file.write(response.content)

    return filename