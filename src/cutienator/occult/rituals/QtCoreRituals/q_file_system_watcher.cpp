//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qfilesystemwatcher.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQFileSystemWatcher', 'CutePlacedQFileSystemWatcher',
//  'ritual_cute_placed_size_QFileSystemWatcher',
//  'ritual_cute_place_QFileSystemWatcher', written by hand on 2026-12-24,
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtCore/qglobal.h>
#if QT_CONFIG(filesystemwatcher)
#if QT_CONFIG(filesystemwatcher)
#include <QtCore/qfilesystemwatcher.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QFileSystemWatcher that Python can take functions over in. Every QFileSystemWatcher
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQFileSystemWatcherCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQFileSystemWatcherCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileSystemWatcherCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileSystemWatcherCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileSystemWatcherCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileSystemWatcherCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileSystemWatcherCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQFileSystemWatcher : public QFileSystemWatcher {
public:
  using QFileSystemWatcher::QFileSystemWatcher;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQFileSystemWatcherCall0 cuteCall = reinterpret_cast<CuteQFileSystemWatcherCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQFileSystemWatcherCall1 cuteCall = reinterpret_cast<CuteQFileSystemWatcherCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQFileSystemWatcherCall2 cuteCall = reinterpret_cast<CuteQFileSystemWatcherCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQFileSystemWatcherCall3 cuteCall = reinterpret_cast<CuteQFileSystemWatcherCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQFileSystemWatcherCall4 cuteCall = reinterpret_cast<CuteQFileSystemWatcherCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQFileSystemWatcherCall5 cuteCall = reinterpret_cast<CuteQFileSystemWatcherCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQFileSystemWatcherCall6 cuteCall = reinterpret_cast<CuteQFileSystemWatcherCall6>(taken[6]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QFileSystemWatcher::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
                            cuteArguments))
      return -1;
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
    return QFileSystemWatcher::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QFileSystemWatcher::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QFileSystemWatcher10metaObjectEv(
    const QFileSystemWatcher *self) {
  return self->metaObject();
}

//  void *QFileSystemWatcher::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QFileSystemWatcher11qt_metacastEPKc(
    QFileSystemWatcher *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QFileSystemWatcher::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QFileSystemWatcher11qt_metacallEN11QMetaObject4CallEiPPv(
    QFileSystemWatcher *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QFileSystemWatcher::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QFileSystemWatcher2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QFileSystemWatcher::tr(s, c, n));
}

//  QFileSystemWatcher::QFileSystemWatcher(QObject *parent)
extern "C" Q_DECL_EXPORT
QFileSystemWatcher *ritual_ZN18QFileSystemWatcherC1EP7QObject(
    QObject *parent) {
  return new CuteQFileSystemWatcher(parent);
}

//  QFileSystemWatcher::QFileSystemWatcher(const QStringList &paths, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QFileSystemWatcher *ritual_ZN18QFileSystemWatcherC1ERK5QListI7QStringEP7QObject(
    const QList<QString> *paths,
    QObject *parent) {
  return new CuteQFileSystemWatcher(*paths, parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQFileSystemWatcher final : public CuteQFileSystemWatcher {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQFileSystemWatcher(CuteEnd end)
      : CuteQFileSystemWatcher(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQFileSystemWatcher() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QFileSystemWatcher(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQFileSystemWatcher));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QFileSystemWatcher *ritual_cute_place_QFileSystemWatcher(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQFileSystemWatcher(
      reinterpret_cast<CutePlacedQFileSystemWatcher::CuteEnd>(end));
}

//  QFileSystemWatcher::~QFileSystemWatcher()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFileSystemWatcherD1Ev(QFileSystemWatcher *self) {
  delete self;
}

//  bool QFileSystemWatcher::addPath(const QString &file)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QFileSystemWatcher7addPathERK7QString(
    QFileSystemWatcher *self,
    const QString *file) {
  return self->addPath(*file);
}

//  QStringList QFileSystemWatcher::addPaths(const QStringList &files)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN18QFileSystemWatcher8addPathsERK5QListI7QStringE(
    QFileSystemWatcher *self,
    const QList<QString> *files) {
  return new QList<QString>(self->addPaths(*files));
}

//  bool QFileSystemWatcher::removePath(const QString &file)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QFileSystemWatcher10removePathERK7QString(
    QFileSystemWatcher *self,
    const QString *file) {
  return self->removePath(*file);
}

//  QStringList QFileSystemWatcher::removePaths(const QStringList &files)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN18QFileSystemWatcher11removePathsERK5QListI7QStringE(
    QFileSystemWatcher *self,
    const QList<QString> *files) {
  return new QList<QString>(self->removePaths(*files));
}

//  QStringList QFileSystemWatcher::files() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK18QFileSystemWatcher5filesEv(
    const QFileSystemWatcher *self) {
  return new QList<QString>(self->files());
}

//  QStringList QFileSystemWatcher::directories() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK18QFileSystemWatcher11directoriesEv(
    const QFileSystemWatcher *self) {
  return new QList<QString>(self->directories());
}

//  a Python function taken by a CuteQFileSystemWatcher, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFileSystemWatcher(
    QFileSystemWatcher *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFileSystemWatcher *>(self)->take(key, call);
}

//  the method list moc wrote for QFileSystemWatcher, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QFileSystemWatcher() {
  return &QFileSystemWatcher::staticMetaObject;
}

#endif  // QT_CONFIG(filesystemwatcher)
#endif  // QT_CONFIG(filesystemwatcher)
