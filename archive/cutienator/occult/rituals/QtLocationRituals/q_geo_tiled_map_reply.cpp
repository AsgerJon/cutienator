//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeotiledmapreply_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeotiledmapreply_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeotilespec_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QGeoTiledMapReply that Python can take functions over in. Every QGeoTiledMapReply
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQGeoTiledMapReplyCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGeoTiledMapReplyCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGeoTiledMapReplyCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoTiledMapReplyCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoTiledMapReplyCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoTiledMapReplyCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoTiledMapReplyCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoTiledMapReplyCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQGeoTiledMapReply : public QGeoTiledMapReply {
public:
  using QGeoTiledMapReply::QGeoTiledMapReply;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QGeoTiledMapReply5abortEv")) {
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

  //  void QGeoTiledMapReply::abort()
  void abort() override {
    if (taken[0]) {
      int handled = 0;
      CuteQGeoTiledMapReplyCall0 call = reinterpret_cast<CuteQGeoTiledMapReplyCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QGeoTiledMapReply::abort();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQGeoTiledMapReplyCall1 call = reinterpret_cast<CuteQGeoTiledMapReplyCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQGeoTiledMapReplyCall2 call = reinterpret_cast<CuteQGeoTiledMapReplyCall2>(taken[2]);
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
      CuteQGeoTiledMapReplyCall3 call = reinterpret_cast<CuteQGeoTiledMapReplyCall3>(taken[3]);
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
      CuteQGeoTiledMapReplyCall4 call = reinterpret_cast<CuteQGeoTiledMapReplyCall4>(taken[4]);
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
      CuteQGeoTiledMapReplyCall5 call = reinterpret_cast<CuteQGeoTiledMapReplyCall5>(taken[5]);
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
      CuteQGeoTiledMapReplyCall6 call = reinterpret_cast<CuteQGeoTiledMapReplyCall6>(taken[6]);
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
      CuteQGeoTiledMapReplyCall7 call = reinterpret_cast<CuteQGeoTiledMapReplyCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QGeoTiledMapReply::metaObject();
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
    return QGeoTiledMapReply::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGeoTiledMapReply::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QGeoTiledMapReply10metaObjectEv(
    const QGeoTiledMapReply *self) {
  return self->metaObject();
}

//  void *QGeoTiledMapReply::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QGeoTiledMapReply11qt_metacastEPKc(
    QGeoTiledMapReply *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGeoTiledMapReply::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QGeoTiledMapReply11qt_metacallEN11QMetaObject4CallEiPPv(
    QGeoTiledMapReply *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QGeoTiledMapReply::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QGeoTiledMapReply2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QGeoTiledMapReply::tr(s, c, n));
}

//  QGeoTiledMapReply::QGeoTiledMapReply(const QGeoTileSpec &spec, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QGeoTiledMapReply *ritual_ZN17QGeoTiledMapReplyC1ERK12QGeoTileSpecP7QObject(
    const QGeoTileSpec *spec,
    QObject *parent) {
  return new CuteQGeoTiledMapReply(*spec, parent);
}

//  QGeoTiledMapReply::QGeoTiledMapReply(Error error, const QString
//      &errorString, QObject *parent)
extern "C" Q_DECL_EXPORT
QGeoTiledMapReply *ritual_ZN17QGeoTiledMapReplyC1ENS_5ErrorERK7QStringP7QObject(
    QGeoTiledMapReply::Error error,
    const QString *errorString,
    QObject *parent) {
  return new CuteQGeoTiledMapReply(error, *errorString, parent);
}

//  QGeoTiledMapReply::~QGeoTiledMapReply()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapReplyD1Ev(QGeoTiledMapReply *self) {
  delete self;
}

//  bool QGeoTiledMapReply::isFinished() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QGeoTiledMapReply10isFinishedEv(
    const QGeoTiledMapReply *self) {
  return self->isFinished();
}

//  Error QGeoTiledMapReply::error() const
extern "C" Q_DECL_EXPORT
QGeoTiledMapReply::Error ritual_ZNK17QGeoTiledMapReply5errorEv(
    const QGeoTiledMapReply *self) {
  return self->error();
}

//  QString QGeoTiledMapReply::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QGeoTiledMapReply11errorStringEv(
    const QGeoTiledMapReply *self) {
  return new QString(self->errorString());
}

//  bool QGeoTiledMapReply::isCached() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QGeoTiledMapReply8isCachedEv(
    const QGeoTiledMapReply *self) {
  return self->isCached();
}

//  QGeoTileSpec QGeoTiledMapReply::tileSpec() const
extern "C" Q_DECL_EXPORT
QGeoTileSpec *ritual_ZNK17QGeoTiledMapReply8tileSpecEv(
    const QGeoTiledMapReply *self) {
  return new QGeoTileSpec(self->tileSpec());
}

//  QByteArray QGeoTiledMapReply::mapImageData() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK17QGeoTiledMapReply12mapImageDataEv(
    const QGeoTiledMapReply *self) {
  return new QByteArray(self->mapImageData());
}

//  QString QGeoTiledMapReply::mapImageFormat() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QGeoTiledMapReply14mapImageFormatEv(
    const QGeoTiledMapReply *self) {
  return new QString(self->mapImageFormat());
}

//  void QGeoTiledMapReply::abort()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapReply5abortEv(QGeoTiledMapReply *self) {
  self->abort();
}

//  void QGeoTiledMapReply::finished()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapReply8finishedEv(QGeoTiledMapReply *self) {
  self->finished();
}

//  void QGeoTiledMapReply::aborted()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapReply7abortedEv(QGeoTiledMapReply *self) {
  self->aborted();
}

//  void QGeoTiledMapReply::errorOccurred(QGeoTiledMapReply::Error error,
//      const QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapReply13errorOccurredENS_5ErrorERK7QString(
    QGeoTiledMapReply *self,
    QGeoTiledMapReply::Error error,
    const QString *errorString) {
  self->errorOccurred(error, *errorString);
}

//  void QGeoTiledMapReply::setError(Error error, const QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapReply8setErrorENS_5ErrorERK7QString(
    QGeoTiledMapReply *self,
    QGeoTiledMapReply::Error error,
    const QString *errorString) {
  self->setError(error, *errorString);
}

//  void QGeoTiledMapReply::setFinished(bool finished)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapReply11setFinishedEb(
    QGeoTiledMapReply *self,
    bool finished) {
  self->setFinished(finished);
}

//  void QGeoTiledMapReply::setCached(bool cached)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapReply9setCachedEb(
    QGeoTiledMapReply *self,
    bool cached) {
  self->setCached(cached);
}

//  void QGeoTiledMapReply::setMapImageData(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapReply15setMapImageDataERK10QByteArray(
    QGeoTiledMapReply *self,
    const QByteArray *data) {
  self->setMapImageData(*data);
}

//  void QGeoTiledMapReply::setMapImageFormat(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoTiledMapReply17setMapImageFormatERK7QString(
    QGeoTiledMapReply *self,
    const QString *format) {
  self->setMapImageFormat(*format);
}

//  a Python function taken by a CuteQGeoTiledMapReply, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoTiledMapReply(
    QGeoTiledMapReply *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoTiledMapReply *>(self)->take(key, call);
}

//  the method list moc wrote for QGeoTiledMapReply, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGeoTiledMapReply() {
  return &QGeoTiledMapReply::staticMetaObject;
}

//  void QGeoTiledMapReply::abort()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGeoTiledMapReply5abortEv(QGeoTiledMapReply *self) {
  self->QGeoTiledMapReply::abort();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QGeoTiledMapReplyPrivate * QGeoTiledMapReply::d_ptr
extern "C" Q_DECL_EXPORT
QGeoTiledMapReplyPrivate *ritual_get_17QGeoTiledMapReply5d_ptr(
    QGeoTiledMapReply *self) {
  return self->d_ptr;
}

//  writes the data member QGeoTiledMapReplyPrivate *
//      QGeoTiledMapReply::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_17QGeoTiledMapReply5d_ptr(
    QGeoTiledMapReply *self,
    QGeoTiledMapReplyPrivate *value) {
  self->d_ptr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QGeoTileSpec, QGeoTiledMapReply *>: QHash<QGeoTileSpec,
//      QGeoTiledMapReply *>()
extern "C" Q_DECL_EXPORT
QHash<QGeoTileSpec, QGeoTiledMapReply *> *ritual_map_make_QHash_QGeoTileSpec_QGeoTiledMapReply_ptr() {
  return new QHash<QGeoTileSpec, QGeoTiledMapReply *>();
}

//  QHash<QGeoTileSpec, QGeoTiledMapReply *>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QGeoTileSpec_QGeoTiledMapReply_ptr(
    QHash<QGeoTileSpec, QGeoTiledMapReply *> *self,
    const QGeoTileSpec *key,
    QGeoTiledMapReply *value) {
  self->insert(*key, value);
}

//  QHash<QGeoTileSpec, QGeoTiledMapReply *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QGeoTileSpec_QGeoTiledMapReply_ptr(
    const QHash<QGeoTileSpec, QGeoTiledMapReply *> *self) {
  return self->size();
}

//  QHash<QGeoTileSpec, QGeoTiledMapReply *>: the key at a place
extern "C" Q_DECL_EXPORT
QGeoTileSpec *ritual_map_key_QHash_QGeoTileSpec_QGeoTiledMapReply_ptr(
    const QHash<QGeoTileSpec, QGeoTiledMapReply *> *self,
    long long index) {
  return new QGeoTileSpec(*std::next(self->keyBegin(), index));
}

//  QHash<QGeoTileSpec, QGeoTiledMapReply *>: the value at a place
extern "C" Q_DECL_EXPORT
QGeoTiledMapReply *ritual_map_value_QHash_QGeoTileSpec_QGeoTiledMapReply_ptr(
    const QHash<QGeoTileSpec, QGeoTiledMapReply *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QGeoTileSpec, QGeoTiledMapReply *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QGeoTileSpec_QGeoTiledMapReply_ptr(
    const QHash<QGeoTileSpec, QGeoTiledMapReply *> *self,
    const QGeoTileSpec *key) {
  return self->contains(*key);
}

//  QHash<QGeoTileSpec, QGeoTiledMapReply *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QGeoTiledMapReply *ritual_map_get_QHash_QGeoTileSpec_QGeoTiledMapReply_ptr(
    const QHash<QGeoTileSpec, QGeoTiledMapReply *> *self,
    const QGeoTileSpec *key) {
  return self->value(*key);
}

//  QHash<QGeoTileSpec, QGeoTiledMapReply *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QGeoTileSpec_QGeoTiledMapReply_ptr(
    QHash<QGeoTileSpec, QGeoTiledMapReply *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHash<QGeoTileSpec, QGeoTiledMapReply *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QGeoTileSpec_QGeoTiledMapReply_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QGeoTileSpec, QGeoTiledMapReply *>>());
}

//  the QMetaAssociation of QHash<QGeoTileSpec, QGeoTiledMapReply *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QGeoTileSpec_QGeoTiledMapReply_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QGeoTileSpec, QGeoTiledMapReply *>>());
}
