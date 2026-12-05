//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpcQuick/6.12.0/QtGrpcQuick/private/qqmlgrpcmetadata_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtGrpcQuick/QtGrpcQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGrpcQuick/6.12.0/QtGrpcQuick/private/qqmlgrpcmetadata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QQmlGrpcMetadata that Python can take functions over in. Every QQmlGrpcMetadata
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlGrpcMetadataCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlGrpcMetadataCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlGrpcMetadataCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlGrpcMetadataCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlGrpcMetadataCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlGrpcMetadataCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlGrpcMetadataCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlGrpcMetadata : public QQmlGrpcMetadata {
public:
  using QQmlGrpcMetadata::QQmlGrpcMetadata;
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
      int handled = 0;
      CuteQQmlGrpcMetadataCall0 call = reinterpret_cast<CuteQQmlGrpcMetadataCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlGrpcMetadataCall1 call = reinterpret_cast<CuteQQmlGrpcMetadataCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlGrpcMetadataCall2 call = reinterpret_cast<CuteQQmlGrpcMetadataCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlGrpcMetadataCall3 call = reinterpret_cast<CuteQQmlGrpcMetadataCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlGrpcMetadataCall4 call = reinterpret_cast<CuteQQmlGrpcMetadataCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlGrpcMetadataCall5 call = reinterpret_cast<CuteQQmlGrpcMetadataCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlGrpcMetadataCall6 call = reinterpret_cast<CuteQQmlGrpcMetadataCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlGrpcMetadata::metaObject();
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
    return QQmlGrpcMetadata::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlGrpcMetadata::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QQmlGrpcMetadata10metaObjectEv(
    const QQmlGrpcMetadata *self) {
  return self->metaObject();
}

//  void *QQmlGrpcMetadata::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QQmlGrpcMetadata11qt_metacastEPKc(
    QQmlGrpcMetadata *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlGrpcMetadata::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QQmlGrpcMetadata11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlGrpcMetadata *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlGrpcMetadata::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QQmlGrpcMetadata2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlGrpcMetadata::tr(s, c, n));
}

//  QQmlGrpcMetadata::QQmlGrpcMetadata(QObject *parent)
extern "C" Q_DECL_EXPORT
QQmlGrpcMetadata *ritual_ZN16QQmlGrpcMetadataC1EP7QObject(QObject *parent) {
  return new CuteQQmlGrpcMetadata(parent);
}

//  QQmlGrpcMetadata::~QQmlGrpcMetadata()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlGrpcMetadataD1Ev(QQmlGrpcMetadata *self) {
  delete self;
}

//  const QMultiHash<QByteArray, QByteArray> &QQmlGrpcMetadata::metadata()
//      const
extern "C" Q_DECL_EXPORT
const QMultiHash<QByteArray, QByteArray> *ritual_ZNKR16QQmlGrpcMetadata8metadataEv(
    const QQmlGrpcMetadata *self) {
  return &(self->metadata());
}

//  const QVariantMap &QQmlGrpcMetadata::data() const
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_ZNK16QQmlGrpcMetadata4dataEv(
    const QQmlGrpcMetadata *self) {
  return new QMap<QString, QVariant>(self->data());
}

//  void QQmlGrpcMetadata::setData(const QVariantMap &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlGrpcMetadata7setDataERK4QMapI7QString8QVariantE(
    QQmlGrpcMetadata *self,
    const QMap<QString, QVariant> *data) {
  self->setData(*data);
}

//  void QQmlGrpcMetadata::dataChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlGrpcMetadata11dataChangedEv(QQmlGrpcMetadata *self) {
  self->dataChanged();
}

//  a Python function taken by a CuteQQmlGrpcMetadata, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlGrpcMetadata(
    QQmlGrpcMetadata *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlGrpcMetadata *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlGrpcMetadata, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlGrpcMetadata() {
  return &QQmlGrpcMetadata::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QVariantMap QQmlGrpcMetadata::m_variantdata
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_get_16QQmlGrpcMetadata13m_variantdata(
    QQmlGrpcMetadata *self) {
  return &self->m_variantdata;
}

//  writes the data member QVariantMap QQmlGrpcMetadata::m_variantdata
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlGrpcMetadata13m_variantdata(
    QQmlGrpcMetadata *self,
    const QMap<QString, QVariant> *value) {
  self->m_variantdata = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qbytearray.h>

//  reads the data member QMultiHash<QByteArray, QByteArray>
//      QQmlGrpcMetadata::m_metadata
extern "C" Q_DECL_EXPORT
QMultiHash<QByteArray, QByteArray> *ritual_get_16QQmlGrpcMetadata10m_metadata(
    QQmlGrpcMetadata *self) {
  return &self->m_metadata;
}

//  writes the data member QMultiHash<QByteArray, QByteArray>
//      QQmlGrpcMetadata::m_metadata
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlGrpcMetadata10m_metadata(
    QQmlGrpcMetadata *self,
    const QMultiHash<QByteArray, QByteArray> *value) {
  self->m_metadata = *value;
}
