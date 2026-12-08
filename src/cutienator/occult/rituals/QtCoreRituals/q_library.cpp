//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qlibrary.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(library)
#if QT_CONFIG(library)
#include <QtCore/qlibrary.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QLibrary that Python can take functions over in. Every QLibrary
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLibraryCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLibraryCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLibraryCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLibraryCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLibraryCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLibraryCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLibraryCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQLibrary : public QLibrary {
public:
  using QLibrary::QLibrary;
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
      CuteQLibraryCall0 cuteCall = reinterpret_cast<CuteQLibraryCall0>(taken[0]);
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
      CuteQLibraryCall1 cuteCall = reinterpret_cast<CuteQLibraryCall1>(taken[1]);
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
      CuteQLibraryCall2 cuteCall = reinterpret_cast<CuteQLibraryCall2>(taken[2]);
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
      CuteQLibraryCall3 cuteCall = reinterpret_cast<CuteQLibraryCall3>(taken[3]);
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
      CuteQLibraryCall4 cuteCall = reinterpret_cast<CuteQLibraryCall4>(taken[4]);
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
      CuteQLibraryCall5 cuteCall = reinterpret_cast<CuteQLibraryCall5>(taken[5]);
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
      CuteQLibraryCall6 cuteCall = reinterpret_cast<CuteQLibraryCall6>(taken[6]);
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

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QLibrary::metaObject();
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
    return QLibrary::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QLibrary::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK8QLibrary10metaObjectEv(const QLibrary *self) {
  return self->metaObject();
}

//  void *QLibrary::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8QLibrary11qt_metacastEPKc(QLibrary *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QLibrary::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN8QLibrary11qt_metacallEN11QMetaObject4CallEiPPv(
    QLibrary *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QLibrary::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8QLibrary2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QLibrary::tr(s, c, n));
}

//  QLibrary::QLibrary(QObject *parent)
extern "C" Q_DECL_EXPORT
QLibrary *ritual_ZN8QLibraryC1EP7QObject(QObject *parent) {
  return new CuteQLibrary(parent);
}

//  QLibrary::QLibrary(const QString &fileName, QObject *parent)
extern "C" Q_DECL_EXPORT
QLibrary *ritual_ZN8QLibraryC1ERK7QStringP7QObject(
    const QString *fileName,
    QObject *parent) {
  return new CuteQLibrary(*fileName, parent);
}

//  QLibrary::QLibrary(const QString &fileName, int verNum, QObject *parent)
extern "C" Q_DECL_EXPORT
QLibrary *ritual_ZN8QLibraryC1ERK7QStringiP7QObject(
    const QString *fileName,
    int verNum,
    QObject *parent) {
  return new CuteQLibrary(*fileName, verNum, parent);
}

//  QLibrary::QLibrary(const QString &fileName, const QString &version,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QLibrary *ritual_ZN8QLibraryC1ERK7QStringS2_P7QObject(
    const QString *fileName,
    const QString *version,
    QObject *parent) {
  return new CuteQLibrary(*fileName, *version, parent);
}

//  QLibrary::~QLibrary()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QLibraryD1Ev(QLibrary *self) {
  delete self;
}

//  QFunctionPointer QLibrary::resolve(const char *symbol)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8QLibrary7resolveEPKc(QLibrary *self, const char *symbol) {
  return reinterpret_cast<void *>(self->resolve(symbol));
}

//  QFunctionPointer QLibrary::resolve(const QString &fileName, const char
//      *symbol)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8QLibrary7resolveERK7QStringPKc(
    const QString *fileName,
    const char *symbol) {
  return reinterpret_cast<void *>(QLibrary::resolve(*fileName, symbol));
}

//  QFunctionPointer QLibrary::resolve(const QString &fileName, int verNum,
//      const char *symbol)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8QLibrary7resolveERK7QStringiPKc(
    const QString *fileName,
    int verNum,
    const char *symbol) {
  return reinterpret_cast<void *>(
      QLibrary::resolve(
          *fileName,
          verNum,
          symbol));
}

//  QFunctionPointer QLibrary::resolve(const QString &fileName, const QString
//      &version, const char *symbol)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8QLibrary7resolveERK7QStringS2_PKc(
    const QString *fileName,
    const QString *version,
    const char *symbol) {
  return reinterpret_cast<void *>(
      QLibrary::resolve(
          *fileName,
          *version,
          symbol));
}

//  bool QLibrary::load()
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QLibrary4loadEv(QLibrary *self) {
  return self->load();
}

//  bool QLibrary::unload()
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QLibrary6unloadEv(QLibrary *self) {
  return self->unload();
}

//  bool QLibrary::isLoaded() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QLibrary8isLoadedEv(const QLibrary *self) {
  return self->isLoaded();
}

//  bool QLibrary::isLibrary(const QString &fileName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QLibrary9isLibraryERK7QString(const QString *fileName) {
  return QLibrary::isLibrary(*fileName);
}

//  void QLibrary::setFileName(const QString &fileName)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QLibrary11setFileNameERK7QString(
    QLibrary *self,
    const QString *fileName) {
  self->setFileName(*fileName);
}

//  QString QLibrary::fileName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QLibrary8fileNameEv(const QLibrary *self) {
  return new QString(self->fileName());
}

//  void QLibrary::setFileNameAndVersion(const QString &fileName, int verNum)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QLibrary21setFileNameAndVersionERK7QStringi(
    QLibrary *self,
    const QString *fileName,
    int verNum) {
  self->setFileNameAndVersion(*fileName, verNum);
}

//  void QLibrary::setFileNameAndVersion(const QString &fileName, const
//      QString &version)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QLibrary21setFileNameAndVersionERK7QStringS2_(
    QLibrary *self,
    const QString *fileName,
    const QString *version) {
  self->setFileNameAndVersion(*fileName, *version);
}

//  QString QLibrary::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QLibrary11errorStringEv(const QLibrary *self) {
  return new QString(self->errorString());
}

//  void QLibrary::setLoadHints(LoadHints hints)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QLibrary12setLoadHintsE6QFlagsINS_8LoadHintEE(
    QLibrary *self,
    int hints) {
  self->setLoadHints(QFlags<QLibrary::LoadHint>::fromInt(hints));
}

//  LoadHints QLibrary::loadHints() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QLibrary9loadHintsEv(const QLibrary *self) {
  return static_cast<int>(self->loadHints().toInt());
}

//  a Python function taken by a CuteQLibrary, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QLibrary(QLibrary *self, const char *key, void *call) {
  return static_cast<CuteQLibrary *>(self)->take(key, call);
}

//  the method list moc wrote for QLibrary, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QLibrary() {
  return &QLibrary::staticMetaObject;
}

#endif  // QT_CONFIG(library)
#endif  // QT_CONFIG(library)
