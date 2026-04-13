***cue2flac*** is a simple tool packing cuesheet and cover front image
inside the FLAC file.

***cue2flac*** works fine on current Debian sid and requires following
packages:

* python3-mutagen;
* python3-chardet.

***cue2flac*** can pack cuesheet inside the FLAC file:

```
cue2flac sample.flac
```

Packing cover front image is optional, only JPEG image:

```
cue2flac -p folder.jpg sample.flac
```

***cue2flac*** can extract cuesheet from FLAC as well if there is one in
metadata and there is only FLAC file inside the parent directory:

```
cue2flac sample.flac
```

More information is available in terminal with the key --help.

```
cue2flac --help
```

***cue2flac*** is free, you can use it in accordance with GNU GPLv3. And feel free to make it better if you want.
