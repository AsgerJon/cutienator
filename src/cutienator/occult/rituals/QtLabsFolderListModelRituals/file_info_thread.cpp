//  Written by dev_tooling.RitualGenerator from the records of QtLabsFolderLi
//  stModel/6.12.0/QtLabsFolderListModel/private/fileinfothread_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtLabsFolderListModel/6.12.0/QtLabsFolderListModel/private/qquickfolderlistmodelglobal_p.h>
#include <QtLabsFolderListModel/QtLabsFolderListModel>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsFolderListModel/6.12.0/QtLabsFolderListModel/private/fileinfothread_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsFolderListModel/6.12.0/QtLabsFolderListModel/private/fileproperty_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsFolderListModel/private/fileinfothread_p.h>
#include <qdiriterator.h>
#include <qpointer.h>
#include <qtimer.h>
#include <QDebug>
#include <QtCore/qloggingcategory.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/labs/folderlistmodel/fileinfothread.cpp, line 225, as _ZN14FileInfoThread3runEv
inline void FileInfoThread::run()
{
    forever {
        bool updateFiles = false;
        QMutexLocker locker(&mutex);
        if (abort) {
            return;
        }
        if (currentPath.isEmpty() || !needUpdate) {
            emit statusChanged(currentPath.isEmpty() ? QQuickFolderListModel::Null : QQuickFolderListModel::Ready);
            condition.wait(&mutex);
        }

        if (abort) {
            return;
        }

        if (!currentPath.isEmpty()) {
            updateFiles = true;
            emit statusChanged(QQuickFolderListModel::Loading);
        }
        if (updateFiles)
            getFileInfos(currentPath);
        locker.unlock();
    }
}

//  from ../qtdeclarative/src/labs/folderlistmodel/fileinfothread.cpp, line 44, as _ZN14FileInfoThreadD1Ev
inline FileInfoThread::~FileInfoThread()
{
    QMutexLocker locker(&mutex);
    abort = true;
    condition.wakeOne();
    locker.unlock();
    wait();
}

//  from ../qtdeclarative/src/labs/folderlistmodel/fileinfothread.cpp, line 53, as _ZN14FileInfoThread5clearEv
inline void FileInfoThread::clear()
{
    QMutexLocker locker(&mutex);
#if QT_CONFIG(filesystemwatcher)
    watcher->removePaths(watcher->files());
    watcher->removePaths(watcher->directories());
#endif
}

//  from ../qtdeclarative/src/labs/folderlistmodel/fileinfothread.cpp, line 62, as _ZN14FileInfoThread10removePathERK7QString
inline void FileInfoThread::removePath(const QString &path)
{
    QMutexLocker locker(&mutex);
#if QT_CONFIG(filesystemwatcher)
    if (!path.startsWith(QLatin1Char(':')))
        watcher->removePath(path);
#else
    Q_UNUSED(path);
#endif
    currentPath.clear();
}

//  from ../qtdeclarative/src/labs/folderlistmodel/fileinfothread.cpp, line 364, as _ZN14FileInfoThread15findChangeRangeERK5QListI12FilePropertyERiS5_
inline void FileInfoThread::findChangeRange(const QList<FileProperty> &list, int &fromIndex, int &toIndex)
{
    if (currentFileList.size() == 0) {
        fromIndex = 0;
        toIndex = list.size();
        return;
    }

    int i;
    int listSize = list.size() < currentFileList.size() ? list.size() : currentFileList.size();
    bool changeFound = false;

    for (i=0; i < listSize; i++) {
        if (list.at(i) != currentFileList.at(i)) {
            changeFound = true;
            break;
        }
    }

    if (changeFound)
        fromIndex = i;
    else
        fromIndex = i-1;

    // For now I let the rest of the list be updated..
    toIndex = list.size() > currentFileList.size() ? list.size() - 1 : currentFileList.size() - 1;
}
//  -----------------------------------------------------------------------

//  A FileInfoThread that Python can take functions over in. Every FileInfoThread
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteFileInfoThreadCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteFileInfoThreadCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteFileInfoThreadCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteFileInfoThreadCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteFileInfoThreadCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteFileInfoThreadCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteFileInfoThreadCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteFileInfoThreadCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteFileInfoThread : public FileInfoThread {
public:
  using FileInfoThread::FileInfoThread;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN7QThread3runEv")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void FileInfoThread::run()
  void run() override {
    if (taken[0]) {
      int handled = 0;
      CuteFileInfoThreadCall0 call = reinterpret_cast<CuteFileInfoThreadCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    FileInfoThread::run();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QThread::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteFileInfoThreadCall1 call = reinterpret_cast<CuteFileInfoThreadCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QThread::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteFileInfoThreadCall2 call = reinterpret_cast<CuteFileInfoThreadCall2>(taken[2]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteFileInfoThreadCall3 call = reinterpret_cast<CuteFileInfoThreadCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteFileInfoThreadCall4 call = reinterpret_cast<CuteFileInfoThreadCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteFileInfoThreadCall5 call = reinterpret_cast<CuteFileInfoThreadCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteFileInfoThreadCall6 call = reinterpret_cast<CuteFileInfoThreadCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteFileInfoThreadCall7 call = reinterpret_cast<CuteFileInfoThreadCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : FileInfoThread::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return FileInfoThread::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *FileInfoThread::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14FileInfoThread10metaObjectEv(
    const FileInfoThread *self) {
  return self->metaObject();
}

//  void *FileInfoThread::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14FileInfoThread11qt_metacastEPKc(
    FileInfoThread *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int FileInfoThread::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14FileInfoThread11qt_metacallEN11QMetaObject4CallEiPPv(
    FileInfoThread *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  FileInfoThread::~FileInfoThread()
extern "C" Q_DECL_EXPORT
void ritual_ZN14FileInfoThreadD1Ev(FileInfoThread *self) {
  delete self;
}

//  void FileInfoThread::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN14FileInfoThread5clearEv(FileInfoThread *self) {
  self->clear();
}

//  void FileInfoThread::removePath(const QString &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN14FileInfoThread10removePathERK7QString(
    FileInfoThread *self,
    const QString *path) {
  self->removePath(*path);
}

#if QT_CONFIG(filesystemwatcher)
//  void FileInfoThread::dirChanged(const QString &directoryPath)
extern "C" Q_DECL_EXPORT
void ritual_ZN14FileInfoThread10dirChangedERK7QString(
    FileInfoThread *self,
    const QString *directoryPath) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "FileInfoThread")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "dirChanged(const QString &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "dirChanged(const QString &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(directoryPath)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}
#endif  // QT_CONFIG(filesystemwatcher)

#if QT_CONFIG(filesystemwatcher)
//  void FileInfoThread::updateFile(const QString &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN14FileInfoThread10updateFileERK7QString(
    FileInfoThread *self,
    const QString *path) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "FileInfoThread")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "updateFile(const QString &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "updateFile(const QString &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(path)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}
#endif  // QT_CONFIG(filesystemwatcher)

//  void FileInfoThread::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN14FileInfoThread3runEv(FileInfoThread *self) {
  self->run();
}

//  void FileInfoThread::findChangeRange(const QList<FileProperty> &list, int
//      &fromIndex, int &toIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN14FileInfoThread15findChangeRangeERK5QListI12FilePropertyERiS5_(
    FileInfoThread *self,
    const QList<FileProperty> *list,
    int *fromIndex,
    int *toIndex) {
  self->findChangeRange(*list, *fromIndex, *toIndex);
}

//  a Python function taken by a CuteFileInfoThread, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_FileInfoThread(
    FileInfoThread *self,
    const char *key,
    void *call) {
  return static_cast<CuteFileInfoThread *>(self)->take(key, call);
}

//  the method list moc wrote for FileInfoThread, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_FileInfoThread() {
  return &FileInfoThread::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool FileInfoThread::scanPending
extern "C" Q_DECL_EXPORT
bool ritual_get_14FileInfoThread11scanPending(FileInfoThread *self) {
  return self->scanPending;
}

//  writes the data member bool FileInfoThread::scanPending
extern "C" Q_DECL_EXPORT
void ritual_set_14FileInfoThread11scanPending(
    FileInfoThread *self,
    bool value) {
  self->scanPending = value;
}

#if QT_CONFIG(filesystemwatcher)
//  reads the data member QFileSystemWatcher * FileInfoThread::watcher
extern "C" Q_DECL_EXPORT
QFileSystemWatcher *ritual_get_14FileInfoThread7watcher(
    FileInfoThread *self) {
  return self->watcher;
}
#endif  // QT_CONFIG(filesystemwatcher)

#if QT_CONFIG(filesystemwatcher)
//  writes the data member QFileSystemWatcher * FileInfoThread::watcher
extern "C" Q_DECL_EXPORT
void ritual_set_14FileInfoThread7watcher(
    FileInfoThread *self,
    QFileSystemWatcher *value) {
  self->watcher = value;
}
#endif  // QT_CONFIG(filesystemwatcher)

//  reads the data member QList<FileProperty> FileInfoThread::currentFileList
extern "C" Q_DECL_EXPORT
QList<FileProperty> *ritual_get_14FileInfoThread15currentFileList(
    FileInfoThread *self) {
  return &self->currentFileList;
}

//  writes the data member QList<FileProperty>
//      FileInfoThread::currentFileList
extern "C" Q_DECL_EXPORT
void ritual_set_14FileInfoThread15currentFileList(
    FileInfoThread *self,
    const QList<FileProperty> *value) {
  self->currentFileList = *value;
}

//  reads the data member QDir::SortFlags FileInfoThread::sortFlags
extern "C" Q_DECL_EXPORT
int ritual_get_14FileInfoThread9sortFlags(FileInfoThread *self) {
  return static_cast<int>(self->sortFlags.toInt());
}

//  writes the data member QDir::SortFlags FileInfoThread::sortFlags
extern "C" Q_DECL_EXPORT
void ritual_set_14FileInfoThread9sortFlags(FileInfoThread *self, int value) {
  self->sortFlags = QFlags<QDir::SortFlag>::fromInt(value);
}

//  reads the data member QString FileInfoThread::currentPath
extern "C" Q_DECL_EXPORT
QString *ritual_get_14FileInfoThread11currentPath(FileInfoThread *self) {
  return new QString(self->currentPath);
}

//  writes the data member QString FileInfoThread::currentPath
extern "C" Q_DECL_EXPORT
void ritual_set_14FileInfoThread11currentPath(
    FileInfoThread *self,
    const QString *value) {
  self->currentPath = *value;
}

//  reads the data member QString FileInfoThread::rootPath
extern "C" Q_DECL_EXPORT
QString *ritual_get_14FileInfoThread8rootPath(FileInfoThread *self) {
  return new QString(self->rootPath);
}

//  writes the data member QString FileInfoThread::rootPath
extern "C" Q_DECL_EXPORT
void ritual_set_14FileInfoThread8rootPath(
    FileInfoThread *self,
    const QString *value) {
  self->rootPath = *value;
}

//  reads the data member QStringList FileInfoThread::nameFilters
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_14FileInfoThread11nameFilters(
    FileInfoThread *self) {
  return &self->nameFilters;
}

//  writes the data member QStringList FileInfoThread::nameFilters
extern "C" Q_DECL_EXPORT
void ritual_set_14FileInfoThread11nameFilters(
    FileInfoThread *self,
    const QList<QString> *value) {
  self->nameFilters = *value;
}

//  reads the data member bool FileInfoThread::needUpdate
extern "C" Q_DECL_EXPORT
bool ritual_get_14FileInfoThread10needUpdate(FileInfoThread *self) {
  return self->needUpdate;
}

//  writes the data member bool FileInfoThread::needUpdate
extern "C" Q_DECL_EXPORT
void ritual_set_14FileInfoThread10needUpdate(
    FileInfoThread *self,
    bool value) {
  self->needUpdate = value;
}

//  reads the data member UpdateTypes FileInfoThread::updateTypes
extern "C" Q_DECL_EXPORT
int ritual_get_14FileInfoThread11updateTypes(FileInfoThread *self) {
  return static_cast<int>(self->updateTypes.toInt());
}

//  writes the data member UpdateTypes FileInfoThread::updateTypes
extern "C" Q_DECL_EXPORT
void ritual_set_14FileInfoThread11updateTypes(
    FileInfoThread *self,
    int value) {
  self->updateTypes = QFlags<FileInfoThread::UpdateType>::fromInt(value);
}

//  reads the data member bool FileInfoThread::showFiles
extern "C" Q_DECL_EXPORT
bool ritual_get_14FileInfoThread9showFiles(FileInfoThread *self) {
  return self->showFiles;
}

//  writes the data member bool FileInfoThread::showFiles
extern "C" Q_DECL_EXPORT
void ritual_set_14FileInfoThread9showFiles(
    FileInfoThread *self,
    bool value) {
  self->showFiles = value;
}

//  reads the data member bool FileInfoThread::showDirs
extern "C" Q_DECL_EXPORT
bool ritual_get_14FileInfoThread8showDirs(FileInfoThread *self) {
  return self->showDirs;
}

//  writes the data member bool FileInfoThread::showDirs
extern "C" Q_DECL_EXPORT
void ritual_set_14FileInfoThread8showDirs(FileInfoThread *self, bool value) {
  self->showDirs = value;
}

//  reads the data member bool FileInfoThread::showDirsFirst
extern "C" Q_DECL_EXPORT
bool ritual_get_14FileInfoThread13showDirsFirst(FileInfoThread *self) {
  return self->showDirsFirst;
}

//  writes the data member bool FileInfoThread::showDirsFirst
extern "C" Q_DECL_EXPORT
void ritual_set_14FileInfoThread13showDirsFirst(
    FileInfoThread *self,
    bool value) {
  self->showDirsFirst = value;
}

//  reads the data member bool FileInfoThread::showDotAndDotDot
extern "C" Q_DECL_EXPORT
bool ritual_get_14FileInfoThread16showDotAndDotDot(FileInfoThread *self) {
  return self->showDotAndDotDot;
}

//  writes the data member bool FileInfoThread::showDotAndDotDot
extern "C" Q_DECL_EXPORT
void ritual_set_14FileInfoThread16showDotAndDotDot(
    FileInfoThread *self,
    bool value) {
  self->showDotAndDotDot = value;
}

//  reads the data member bool FileInfoThread::showDot
extern "C" Q_DECL_EXPORT
bool ritual_get_14FileInfoThread7showDot(FileInfoThread *self) {
  return self->showDot;
}

//  writes the data member bool FileInfoThread::showDot
extern "C" Q_DECL_EXPORT
void ritual_set_14FileInfoThread7showDot(FileInfoThread *self, bool value) {
  self->showDot = value;
}

//  reads the data member bool FileInfoThread::showDotDot
extern "C" Q_DECL_EXPORT
bool ritual_get_14FileInfoThread10showDotDot(FileInfoThread *self) {
  return self->showDotDot;
}

//  writes the data member bool FileInfoThread::showDotDot
extern "C" Q_DECL_EXPORT
void ritual_set_14FileInfoThread10showDotDot(
    FileInfoThread *self,
    bool value) {
  self->showDotDot = value;
}

//  reads the data member bool FileInfoThread::showHidden
extern "C" Q_DECL_EXPORT
bool ritual_get_14FileInfoThread10showHidden(FileInfoThread *self) {
  return self->showHidden;
}

//  writes the data member bool FileInfoThread::showHidden
extern "C" Q_DECL_EXPORT
void ritual_set_14FileInfoThread10showHidden(
    FileInfoThread *self,
    bool value) {
  self->showHidden = value;
}

//  reads the data member bool FileInfoThread::showOnlyReadable
extern "C" Q_DECL_EXPORT
bool ritual_get_14FileInfoThread16showOnlyReadable(FileInfoThread *self) {
  return self->showOnlyReadable;
}

//  writes the data member bool FileInfoThread::showOnlyReadable
extern "C" Q_DECL_EXPORT
void ritual_set_14FileInfoThread16showOnlyReadable(
    FileInfoThread *self,
    bool value) {
  self->showOnlyReadable = value;
}

//  reads the data member bool FileInfoThread::caseSensitive
extern "C" Q_DECL_EXPORT
bool ritual_get_14FileInfoThread13caseSensitive(FileInfoThread *self) {
  return self->caseSensitive;
}

//  writes the data member bool FileInfoThread::caseSensitive
extern "C" Q_DECL_EXPORT
void ritual_set_14FileInfoThread13caseSensitive(
    FileInfoThread *self,
    bool value) {
  self->caseSensitive = value;
}
