//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qinternalmimedata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qinternalmimedata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QInternalMimeData may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQInternalMimeData : QInternalMimeData {
  using QInternalMimeData::retrieveData;
};

//  A QInternalMimeData that Python can take functions over in. Every QInternalMimeData
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQInternalMimeDataCall0)(const void *, const QString *, int *);
typedef const QList<QString> * (*CuteQInternalMimeDataCall1)(const void *, int *);
typedef const QVariant * (*CuteQInternalMimeDataCall2)(const void *, const QString *, const QMetaType *, int *);
typedef bool (*CuteQInternalMimeDataCall3)(const void *, const QString *, int *);
typedef const QList<QString> * (*CuteQInternalMimeDataCall4)(const void *, int *);
typedef const QVariant * (*CuteQInternalMimeDataCall5)(const void *, const QString *, const QMetaType *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQInternalMimeDataCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQInternalMimeDataCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQInternalMimeDataCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQInternalMimeDataCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQInternalMimeDataCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQInternalMimeDataCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQInternalMimeDataCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQInternalMimeData : public QInternalMimeData {
public:
  using QInternalMimeData::QInternalMimeData;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK9QMimeData9hasFormatERK7QString")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QMimeData7formatsEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QMimeData12retrieveDataERK7QString9QMetaType")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QInternalMimeData13hasFormat_sysERK7QString")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QInternalMimeData11formats_sysEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QInternalMimeData16retrieveData_sysERK7QString9QMetaType")) {
      taken[5] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QInternalMimeData::hasFormat(const QString &mimeType) const
  bool hasFormat(const QString &mimeType) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQInternalMimeDataCall0 cuteCall = reinterpret_cast<CuteQInternalMimeDataCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &mimeType, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QInternalMimeData::hasFormat(mimeType);
  }

  //  QStringList QInternalMimeData::formats() const
  QStringList formats() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQInternalMimeDataCall1 cuteCall = reinterpret_cast<CuteQInternalMimeDataCall1>(taken[1]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QInternalMimeData::formats();
  }

  //  QVariant QInternalMimeData::retrieveData(const QString &mimeType,
  //      QMetaType type) const
  QVariant retrieveData(
      const QString &mimeType,
      QMetaType type) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQInternalMimeDataCall2 cuteCall = reinterpret_cast<CuteQInternalMimeDataCall2>(taken[2]);
      const QVariant * cuteGiven = cuteCall(this, &mimeType, &type, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QInternalMimeData::retrieveData(mimeType, type);
  }

  //  bool QInternalMimeData::hasFormat_sys(const QString &mimeType) const
  bool hasFormat_sys(const QString &mimeType) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQInternalMimeDataCall3 cuteCall = reinterpret_cast<CuteQInternalMimeDataCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &mimeType, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QStringList QInternalMimeData::formats_sys() const
  QStringList formats_sys() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQInternalMimeDataCall4 cuteCall = reinterpret_cast<CuteQInternalMimeDataCall4>(taken[4]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStringList();
  }

  //  QVariant QInternalMimeData::retrieveData_sys(const QString &mimeType,
  //      QMetaType type) const
  QVariant retrieveData_sys(
      const QString &mimeType,
      QMetaType type) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQInternalMimeDataCall5 cuteCall = reinterpret_cast<CuteQInternalMimeDataCall5>(taken[5]);
      const QVariant * cuteGiven = cuteCall(this, &mimeType, &type, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVariant();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQInternalMimeDataCall6 cuteCall = reinterpret_cast<CuteQInternalMimeDataCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQInternalMimeDataCall7 cuteCall = reinterpret_cast<CuteQInternalMimeDataCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQInternalMimeDataCall8 cuteCall = reinterpret_cast<CuteQInternalMimeDataCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQInternalMimeDataCall9 cuteCall = reinterpret_cast<CuteQInternalMimeDataCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQInternalMimeDataCall10 cuteCall = reinterpret_cast<CuteQInternalMimeDataCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQInternalMimeDataCall11 cuteCall = reinterpret_cast<CuteQInternalMimeDataCall11>(taken[11]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQInternalMimeDataCall12 cuteCall = reinterpret_cast<CuteQInternalMimeDataCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : QInternalMimeData::metaObject();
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
    return QInternalMimeData::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QInternalMimeData::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QInternalMimeData10metaObjectEv(
    const QInternalMimeData *self) {
  return self->metaObject();
}

//  void *QInternalMimeData::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QInternalMimeData11qt_metacastEPKc(
    QInternalMimeData *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QInternalMimeData::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QInternalMimeData11qt_metacallEN11QMetaObject4CallEiPPv(
    QInternalMimeData *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QInternalMimeData::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QInternalMimeData2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QInternalMimeData::tr(s, c, n));
}

//  QInternalMimeData::~QInternalMimeData()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QInternalMimeDataD1Ev(QInternalMimeData *self) {
  delete self;
}

//  bool QInternalMimeData::hasFormat(const QString &mimeType) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QInternalMimeData9hasFormatERK7QString(
    const QInternalMimeData *self,
    const QString *mimeType) {
  return self->hasFormat(*mimeType);
}

//  QStringList QInternalMimeData::formats() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK17QInternalMimeData7formatsEv(
    const QInternalMimeData *self) {
  return new QList<QString>(self->formats());
}

//  bool QInternalMimeData::canReadData(const QString &mimeType)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QInternalMimeData11canReadDataERK7QString(
    const QString *mimeType) {
  return QInternalMimeData::canReadData(*mimeType);
}

//  QStringList QInternalMimeData::formatsHelper(const QMimeData *data)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN17QInternalMimeData13formatsHelperEPK9QMimeData(
    const QMimeData *data) {
  return new QList<QString>(QInternalMimeData::formatsHelper(data));
}

//  bool QInternalMimeData::hasFormatHelper(const QString &mimeType, const
//      QMimeData *data)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QInternalMimeData15hasFormatHelperERK7QStringPK9QMimeData(
    const QString *mimeType,
    const QMimeData *data) {
  return QInternalMimeData::hasFormatHelper(*mimeType, data);
}

//  QByteArray QInternalMimeData::renderDataHelper(const QString &mimeType,
//      const QMimeData *data)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN17QInternalMimeData16renderDataHelperERK7QStringPK9QMimeData(
    const QString *mimeType,
    const QMimeData *data) {
  return new QByteArray(
      QInternalMimeData::renderDataHelper(
          *mimeType,
          data));
}

//  QVariant QInternalMimeData::retrieveData(const QString &mimeType,
//      QMetaType type) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK17QInternalMimeData12retrieveDataERK7QString9QMetaType(
    const QInternalMimeData *self,
    const QString *mimeType,
    const QMetaType *type) {
  return new QVariant(self->retrieveData(*mimeType, *type));
}

//  bool QInternalMimeData::hasFormat_sys(const QString &mimeType) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QInternalMimeData13hasFormat_sysERK7QString(
    const QInternalMimeData *self,
    const QString *mimeType) {
  return self->hasFormat_sys(*mimeType);
}

//  QStringList QInternalMimeData::formats_sys() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK17QInternalMimeData11formats_sysEv(
    const QInternalMimeData *self) {
  return new QList<QString>(self->formats_sys());
}

//  QVariant QInternalMimeData::retrieveData_sys(const QString &mimeType,
//      QMetaType type) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK17QInternalMimeData16retrieveData_sysERK7QString9QMetaType(
    const QInternalMimeData *self,
    const QString *mimeType,
    const QMetaType *type) {
  return new QVariant(self->retrieveData_sys(*mimeType, *type));
}

//  a Python function taken by a CuteQInternalMimeData, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QInternalMimeData(
    QInternalMimeData *self,
    const char *key,
    void *call) {
  return static_cast<CuteQInternalMimeData *>(self)->take(key, call);
}

//  the method list moc wrote for QInternalMimeData, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QInternalMimeData() {
  return &QInternalMimeData::staticMetaObject;
}

//  bool QInternalMimeData::hasFormat(const QString &mimeType) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QInternalMimeData9hasFormatERK7QString(
    const QInternalMimeData *self,
    const QString *mimeType) {
  return self->QInternalMimeData::hasFormat(*mimeType);
}

//  QVariant QInternalMimeData::retrieveData(const QString &mimeType,
//      QMetaType type) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK17QInternalMimeData12retrieveDataERK7QString9QMetaType(
    const QInternalMimeData *self,
    const QString *mimeType,
    const QMetaType *type) {
  return new QVariant(
      static_cast<const OwnQInternalMimeData *>(self)->OwnQInternalMimeData::retrieveData(
          *mimeType,
          *type));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QInternalMimeData::QInternalMimeData()
extern "C" Q_DECL_EXPORT
QInternalMimeData *ritual_ZN17QInternalMimeDataC1Ev() {
  return new CuteQInternalMimeData();
}

//  QStringList QInternalMimeData::formats() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK17QInternalMimeData7formatsEv(
    const QInternalMimeData *self) {
  return new QList<QString>(self->QInternalMimeData::formats());
}
