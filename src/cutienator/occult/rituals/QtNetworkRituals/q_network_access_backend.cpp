//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qnetworkaccessbackend_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qnetworkaccessbackend_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtNetwork/qsslconfiguration.h>
#include <QtNetwork/qsslerror.h>
#include <QtCore/qbytearrayview.h>
#include <QtNetwork/qnetworkproxy.h>
#include <QtCore/qurl.h>
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtNetwork/qhttpheaders.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QNetworkAccessBackend that Python can take functions over in. Every QNetworkAccessBackend
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQNetworkAccessBackendCall0)(const void *, int *);
typedef void (*CuteQNetworkAccessBackendCall1)(const void *, int *);
typedef void (*CuteQNetworkAccessBackendCall2)(const void *, int *);
#if QT_CONFIG(ssl)
typedef void (*CuteQNetworkAccessBackendCall3)(const void *, const QSslConfiguration *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef const QSslConfiguration * (*CuteQNetworkAccessBackendCall4)(const void *, int *);
#endif  // QT_CONFIG(ssl)
typedef void (*CuteQNetworkAccessBackendCall5)(const void *, int *);
typedef void (*CuteQNetworkAccessBackendCall6)(const void *, const QList<QSslError> *, int *);
typedef qint64 (*CuteQNetworkAccessBackendCall7)(const void *, int *);
typedef const QByteArrayView * (*CuteQNetworkAccessBackendCall8)(const void *, int *);
typedef void (*CuteQNetworkAccessBackendCall9)(const void *, qint64, int *);
typedef qint64 (*CuteQNetworkAccessBackendCall10)(const void *, char *, qint64, int *);
typedef bool (*CuteQNetworkAccessBackendCall11)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNetworkAccessBackendCall12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNetworkAccessBackendCall13)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessBackendCall14)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessBackendCall15)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessBackendCall16)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessBackendCall17)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessBackendCall18)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQNetworkAccessBackend : public QNetworkAccessBackend {
public:
  using QNetworkAccessBackend::QNetworkAccessBackend;
  void *taken[19] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend5startEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend4openEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend5closeEv")) {
      taken[2] = call;
      return true;
    }
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend19setSslConfigurationERK17QSslConfiguration")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZNK21QNetworkAccessBackend16sslConfigurationEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend15ignoreSslErrorsEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend15ignoreSslErrorsERK5QListI9QSslErrorE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QNetworkAccessBackend14bytesAvailableEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend11readPointerEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend18advanceReadPointerEx")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend4readEPcx")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QNetworkAccessBackend10wantToReadEv")) {
      taken[11] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QNetworkAccessBackend::start()
  bool start() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall0 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkAccessBackend::start();
  }

  //  void QNetworkAccessBackend::open()
  void open() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall1 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QNetworkAccessBackend::close()
  void close() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall2 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

#if QT_CONFIG(ssl)
  //  void QNetworkAccessBackend::setSslConfiguration(const
  //      QSslConfiguration &configuration)
  void setSslConfiguration(const QSslConfiguration &configuration) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall3 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall3>(taken[3]);
      cuteCall(this, &configuration, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkAccessBackend::setSslConfiguration(configuration);
  }
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
  //  QSslConfiguration QNetworkAccessBackend::sslConfiguration() const
  QSslConfiguration sslConfiguration() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall4 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall4>(taken[4]);
      const QSslConfiguration * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QNetworkAccessBackend::sslConfiguration();
  }
#endif  // QT_CONFIG(ssl)

  //  void QNetworkAccessBackend::ignoreSslErrors()
  void ignoreSslErrors() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall5 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkAccessBackend::ignoreSslErrors();
  }

  //  void QNetworkAccessBackend::ignoreSslErrors(const QList<QSslError>
  //      &errors)
  void ignoreSslErrors(const QList<QSslError> &errors) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall6 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall6>(taken[6]);
      cuteCall(this, &errors, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkAccessBackend::ignoreSslErrors(errors);
  }

  //  qint64 QNetworkAccessBackend::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall7 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall7>(taken[7]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return qint64();
  }

  //  QByteArrayView QNetworkAccessBackend::readPointer()
  QByteArrayView readPointer() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall8 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall8>(taken[8]);
      const QByteArrayView * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QNetworkAccessBackend::readPointer();
  }

  //  void QNetworkAccessBackend::advanceReadPointer(qint64 distance)
  void advanceReadPointer(qint64 distance) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall9 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall9>(taken[9]);
      cuteCall(this, distance, &cuteHandled);
      if (cuteHandled) return;
    }
    QNetworkAccessBackend::advanceReadPointer(distance);
  }

  //  qint64 QNetworkAccessBackend::read(char *data, qint64 maxlen)
  qint64 read(char *data, qint64 maxlen) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall10 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall10>(taken[10]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkAccessBackend::read(data, maxlen);
  }

  //  bool QNetworkAccessBackend::wantToRead()
  bool wantToRead() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall11 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkAccessBackend::wantToRead();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall12 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall13 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall14 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall15 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall16 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall17 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall17>(taken[17]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQNetworkAccessBackendCall18 cuteCall = reinterpret_cast<CuteQNetworkAccessBackendCall18>(taken[18]);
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
    return cuteClassMeta ? cuteClassMeta : QNetworkAccessBackend::metaObject();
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
    return QNetworkAccessBackend::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QNetworkAccessBackend::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QNetworkAccessBackend10metaObjectEv(
    const QNetworkAccessBackend *self) {
  return self->metaObject();
}

//  void *QNetworkAccessBackend::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QNetworkAccessBackend11qt_metacastEPKc(
    QNetworkAccessBackend *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QNetworkAccessBackend::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QNetworkAccessBackend11qt_metacallEN11QMetaObject4CallEiPPv(
    QNetworkAccessBackend *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QNetworkAccessBackend::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QNetworkAccessBackend2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QNetworkAccessBackend::tr(s, c, n));
}

//  QNetworkAccessBackendPrivate *QNetworkAccessBackend::d_func()
extern "C" Q_DECL_EXPORT
QNetworkAccessBackendPrivate *ritual_ZN21QNetworkAccessBackend6d_funcEv(
    QNetworkAccessBackend *self) {
  return self->d_func();
}

//  const QNetworkAccessBackendPrivate *QNetworkAccessBackend::d_func() const
extern "C" Q_DECL_EXPORT
const QNetworkAccessBackendPrivate *ritual_ZNK21QNetworkAccessBackend6d_funcEv(
    const QNetworkAccessBackend *self) {
  return self->d_func();
}

//  QNetworkAccessBackend::QNetworkAccessBackend(TargetTypes targetTypes,
//      SecurityFeatures securityFeatures, IOFeatures ioFeatures)
extern "C" Q_DECL_EXPORT
QNetworkAccessBackend *ritual_ZN21QNetworkAccessBackendC1E6QFlagsINS_10TargetTypeEES0_INS_15SecurityFeatureEES0_INS_9IOFeatureEE(
    int targetTypes,
    int securityFeatures,
    int ioFeatures) {
  return new CuteQNetworkAccessBackend(
      QFlags<QNetworkAccessBackend::TargetType>::fromInt(targetTypes),
      QFlags<QNetworkAccessBackend::SecurityFeature>::fromInt(securityFeatures),
      QFlags<QNetworkAccessBackend::IOFeature>::fromInt(ioFeatures));
}

//  QNetworkAccessBackend::QNetworkAccessBackend(TargetTypes targetTypes)
extern "C" Q_DECL_EXPORT
QNetworkAccessBackend *ritual_ZN21QNetworkAccessBackendC1E6QFlagsINS_10TargetTypeEE(
    int targetTypes) {
  return new CuteQNetworkAccessBackend(
      QFlags<QNetworkAccessBackend::TargetType>::fromInt(targetTypes));
}

//  QNetworkAccessBackend::QNetworkAccessBackend(TargetTypes targetTypes,
//      SecurityFeatures securityFeatures)
extern "C" Q_DECL_EXPORT
QNetworkAccessBackend *ritual_ZN21QNetworkAccessBackendC1E6QFlagsINS_10TargetTypeEES0_INS_15SecurityFeatureEE(
    int targetTypes,
    int securityFeatures) {
  return new CuteQNetworkAccessBackend(
      QFlags<QNetworkAccessBackend::TargetType>::fromInt(targetTypes),
      QFlags<QNetworkAccessBackend::SecurityFeature>::fromInt(securityFeatures));
}

//  QNetworkAccessBackend::QNetworkAccessBackend(TargetTypes targetTypes,
//      IOFeatures ioFeatures)
extern "C" Q_DECL_EXPORT
QNetworkAccessBackend *ritual_ZN21QNetworkAccessBackendC1E6QFlagsINS_10TargetTypeEES0_INS_9IOFeatureEE(
    int targetTypes,
    int ioFeatures) {
  return new CuteQNetworkAccessBackend(
      QFlags<QNetworkAccessBackend::TargetType>::fromInt(targetTypes),
      QFlags<QNetworkAccessBackend::IOFeature>::fromInt(ioFeatures));
}

//  QNetworkAccessBackend::~QNetworkAccessBackend()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackendD1Ev(QNetworkAccessBackend *self) {
  delete self;
}

//  SecurityFeatures QNetworkAccessBackend::securityFeatures() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QNetworkAccessBackend16securityFeaturesEv(
    const QNetworkAccessBackend *self) {
  return static_cast<int>(self->securityFeatures().toInt());
}

//  TargetTypes QNetworkAccessBackend::targetTypes() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QNetworkAccessBackend11targetTypesEv(
    const QNetworkAccessBackend *self) {
  return static_cast<int>(self->targetTypes().toInt());
}

//  IOFeatures QNetworkAccessBackend::ioFeatures() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QNetworkAccessBackend10ioFeaturesEv(
    const QNetworkAccessBackend *self) {
  return static_cast<int>(self->ioFeatures().toInt());
}

//  bool QNetworkAccessBackend::needsResetableUploadData() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QNetworkAccessBackend24needsResetableUploadDataEv(
    const QNetworkAccessBackend *self) {
  return self->needsResetableUploadData();
}

//  bool QNetworkAccessBackend::start()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QNetworkAccessBackend5startEv(QNetworkAccessBackend *self) {
  return self->start();
}

//  void QNetworkAccessBackend::open()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend4openEv(QNetworkAccessBackend *self) {
  self->open();
}

//  void QNetworkAccessBackend::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend5closeEv(QNetworkAccessBackend *self) {
  self->close();
}

#if QT_CONFIG(ssl)
//  void QNetworkAccessBackend::setSslConfiguration(const QSslConfiguration
//      &configuration)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend19setSslConfigurationERK17QSslConfiguration(
    QNetworkAccessBackend *self,
    const QSslConfiguration *configuration) {
  self->setSslConfiguration(*configuration);
}
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
//  QSslConfiguration QNetworkAccessBackend::sslConfiguration() const
extern "C" Q_DECL_EXPORT
QSslConfiguration *ritual_ZNK21QNetworkAccessBackend16sslConfigurationEv(
    const QNetworkAccessBackend *self) {
  return new QSslConfiguration(self->sslConfiguration());
}
#endif  // QT_CONFIG(ssl)

//  void QNetworkAccessBackend::ignoreSslErrors()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend15ignoreSslErrorsEv(
    QNetworkAccessBackend *self) {
  self->ignoreSslErrors();
}

//  void QNetworkAccessBackend::ignoreSslErrors(const QList<QSslError>
//      &errors)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend15ignoreSslErrorsERK5QListI9QSslErrorE(
    QNetworkAccessBackend *self,
    const QList<QSslError> *errors) {
  self->ignoreSslErrors(*errors);
}

//  qint64 QNetworkAccessBackend::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK21QNetworkAccessBackend14bytesAvailableEv(
    const QNetworkAccessBackend *self) {
  return self->bytesAvailable();
}

//  QByteArrayView QNetworkAccessBackend::readPointer()
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZN21QNetworkAccessBackend11readPointerEv(
    QNetworkAccessBackend *self) {
  return new QByteArrayView(self->readPointer());
}

//  void QNetworkAccessBackend::advanceReadPointer(qint64 distance)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend18advanceReadPointerEx(
    QNetworkAccessBackend *self,
    qint64 distance) {
  self->advanceReadPointer(distance);
}

//  qint64 QNetworkAccessBackend::read(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN21QNetworkAccessBackend4readEPcx(
    QNetworkAccessBackend *self,
    char *data,
    qint64 maxlen) {
  return self->read(data, maxlen);
}

//  bool QNetworkAccessBackend::wantToRead()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QNetworkAccessBackend10wantToReadEv(
    QNetworkAccessBackend *self) {
  return self->wantToRead();
}

#if QT_CONFIG(networkproxy)
//  QList<QNetworkProxy> QNetworkAccessBackend::proxyList() const
extern "C" Q_DECL_EXPORT
QList<QNetworkProxy> *ritual_ZNK21QNetworkAccessBackend9proxyListEv(
    const QNetworkAccessBackend *self) {
  return new QList<QNetworkProxy>(self->proxyList());
}
#endif  // QT_CONFIG(networkproxy)

//  QUrl QNetworkAccessBackend::url() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK21QNetworkAccessBackend3urlEv(
    const QNetworkAccessBackend *self) {
  return new QUrl(self->url());
}

//  void QNetworkAccessBackend::setUrl(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend6setUrlERK4QUrl(
    QNetworkAccessBackend *self,
    const QUrl *url) {
  self->setUrl(*url);
}

//  QVariant QNetworkAccessBackend::header(QNetworkRequest::KnownHeaders
//      header) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK21QNetworkAccessBackend6headerEN15QNetworkRequest12KnownHeadersE(
    const QNetworkAccessBackend *self,
    QNetworkRequest::KnownHeaders header) {
  return new QVariant(self->header(header));
}

//  void QNetworkAccessBackend::setHeader(QNetworkRequest::KnownHeaders
//      header, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend9setHeaderEN15QNetworkRequest12KnownHeadersERK8QVariant(
    QNetworkAccessBackend *self,
    QNetworkRequest::KnownHeaders header,
    const QVariant *value) {
  self->setHeader(header, *value);
}

//  QByteArray QNetworkAccessBackend::rawHeader(const QByteArray &header)
//      const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK21QNetworkAccessBackend9rawHeaderERK10QByteArray(
    const QNetworkAccessBackend *self,
    const QByteArray *header) {
  return new QByteArray(self->rawHeader(*header));
}

//  void QNetworkAccessBackend::setRawHeader(const QByteArray &header, const
//      QByteArray &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend12setRawHeaderERK10QByteArrayS2_(
    QNetworkAccessBackend *self,
    const QByteArray *header,
    const QByteArray *value) {
  self->setRawHeader(*header, *value);
}

//  QHttpHeaders QNetworkAccessBackend::headers() const
extern "C" Q_DECL_EXPORT
QHttpHeaders *ritual_ZNK21QNetworkAccessBackend7headersEv(
    const QNetworkAccessBackend *self) {
  return new QHttpHeaders(self->headers());
}

//  void QNetworkAccessBackend::setHeaders(const QHttpHeaders &newHeaders)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend10setHeadersERK12QHttpHeaders(
    QNetworkAccessBackend *self,
    const QHttpHeaders *newHeaders) {
  self->setHeaders(*newHeaders);
}

//  void QNetworkAccessBackend::setHeaders(QHttpHeaders &&newHeaders)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend10setHeadersEO12QHttpHeaders(
    QNetworkAccessBackend *self,
    QHttpHeaders *newHeaders) {
  self->setHeaders(std::move(*newHeaders));
}

//  QNetworkAccessManager::Operation QNetworkAccessBackend::operation() const
extern "C" Q_DECL_EXPORT
QNetworkAccessManager::Operation ritual_ZNK21QNetworkAccessBackend9operationEv(
    const QNetworkAccessBackend *self) {
  return self->operation();
}

//  bool QNetworkAccessBackend::isCachingEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QNetworkAccessBackend16isCachingEnabledEv(
    const QNetworkAccessBackend *self) {
  return self->isCachingEnabled();
}

//  void QNetworkAccessBackend::setCachingEnabled(bool canCache)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend17setCachingEnabledEb(
    QNetworkAccessBackend *self,
    bool canCache) {
  self->setCachingEnabled(canCache);
}

//  void QNetworkAccessBackend::setAttribute(QNetworkRequest::Attribute
//      attribute, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend12setAttributeEN15QNetworkRequest9AttributeERK8QVariant(
    QNetworkAccessBackend *self,
    QNetworkRequest::Attribute attribute,
    const QVariant *value) {
  self->setAttribute(attribute, *value);
}

//  QIODevice *QNetworkAccessBackend::createUploadByteDevice()
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZN21QNetworkAccessBackend22createUploadByteDeviceEv(
    QNetworkAccessBackend *self) {
  return self->createUploadByteDevice();
}

//  QIODevice *QNetworkAccessBackend::uploadByteDevice()
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZN21QNetworkAccessBackend16uploadByteDeviceEv(
    QNetworkAccessBackend *self) {
  return self->uploadByteDevice();
}

//  QAbstractNetworkCache *QNetworkAccessBackend::networkCache() const
extern "C" Q_DECL_EXPORT
QAbstractNetworkCache *ritual_ZNK21QNetworkAccessBackend12networkCacheEv(
    const QNetworkAccessBackend *self) {
  return self->networkCache();
}

//  void QNetworkAccessBackend::readyRead()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend9readyReadEv(
    QNetworkAccessBackend *self) {
  self->readyRead();
}

//  void QNetworkAccessBackend::finished()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend8finishedEv(
    QNetworkAccessBackend *self) {
  self->finished();
}

//  void QNetworkAccessBackend::error(QNetworkReply::NetworkError code, const
//      QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend5errorEN13QNetworkReply12NetworkErrorERK7QString(
    QNetworkAccessBackend *self,
    QNetworkReply::NetworkError code,
    const QString *errorString) {
  self->error(code, *errorString);
}

#if !defined(QT_NO_NETWORKPROXY)
//  void QNetworkAccessBackend::proxyAuthenticationRequired(const
//      QNetworkProxy &proxy, QAuthenticator *auth)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend27proxyAuthenticationRequiredERK13QNetworkProxyP14QAuthenticator(
    QNetworkAccessBackend *self,
    const QNetworkProxy *proxy,
    QAuthenticator *auth) {
  self->proxyAuthenticationRequired(*proxy, auth);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  void QNetworkAccessBackend::authenticationRequired(QAuthenticator *auth)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend22authenticationRequiredEP14QAuthenticator(
    QNetworkAccessBackend *self,
    QAuthenticator *auth) {
  self->authenticationRequired(auth);
}

//  void QNetworkAccessBackend::metaDataChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend15metaDataChangedEv(
    QNetworkAccessBackend *self) {
  self->metaDataChanged();
}

//  void QNetworkAccessBackend::redirectionRequested(const QUrl &destination)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend20redirectionRequestedERK4QUrl(
    QNetworkAccessBackend *self,
    const QUrl *destination) {
  self->redirectionRequested(*destination);
}

//  void QNetworkAccessBackend::setReplyPrivate(QNetworkReplyImplPrivate
//      *reply)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend15setReplyPrivateEP24QNetworkReplyImplPrivate(
    QNetworkAccessBackend *self,
    QNetworkReplyImplPrivate *reply) {
  self->setReplyPrivate(reply);
}

//  void
//      QNetworkAccessBackend::setManagerPrivate(QNetworkAccessManagerPrivate
//      *manager)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend17setManagerPrivateEP28QNetworkAccessManagerPrivate(
    QNetworkAccessBackend *self,
    QNetworkAccessManagerPrivate *manager) {
  self->setManagerPrivate(manager);
}

//  bool QNetworkAccessBackend::isSynchronous() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QNetworkAccessBackend13isSynchronousEv(
    const QNetworkAccessBackend *self) {
  return self->isSynchronous();
}

//  void QNetworkAccessBackend::setSynchronous(bool synchronous)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessBackend14setSynchronousEb(
    QNetworkAccessBackend *self,
    bool synchronous) {
  self->setSynchronous(synchronous);
}

//  a Python function taken by a CuteQNetworkAccessBackend, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QNetworkAccessBackend(
    QNetworkAccessBackend *self,
    const char *key,
    void *call) {
  return static_cast<CuteQNetworkAccessBackend *>(self)->take(key, call);
}

//  the method list moc wrote for QNetworkAccessBackend, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QNetworkAccessBackend() {
  return &QNetworkAccessBackend::staticMetaObject;
}

//  bool QNetworkAccessBackend::start()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN21QNetworkAccessBackend5startEv(
    QNetworkAccessBackend *self) {
  return self->QNetworkAccessBackend::start();
}

#if QT_CONFIG(ssl)
//  void QNetworkAccessBackend::setSslConfiguration(const QSslConfiguration
//      &configuration)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QNetworkAccessBackend19setSslConfigurationERK17QSslConfiguration(
    QNetworkAccessBackend *self,
    const QSslConfiguration *configuration) {
  self->QNetworkAccessBackend::setSslConfiguration(*configuration);
}
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
//  QSslConfiguration QNetworkAccessBackend::sslConfiguration() const
extern "C" Q_DECL_EXPORT
QSslConfiguration *ritual_own_ZNK21QNetworkAccessBackend16sslConfigurationEv(
    const QNetworkAccessBackend *self) {
  return new QSslConfiguration(
      self->QNetworkAccessBackend::sslConfiguration());
}
#endif  // QT_CONFIG(ssl)

//  void QNetworkAccessBackend::ignoreSslErrors()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QNetworkAccessBackend15ignoreSslErrorsEv(
    QNetworkAccessBackend *self) {
  self->QNetworkAccessBackend::ignoreSslErrors();
}

//  QByteArrayView QNetworkAccessBackend::readPointer()
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_own_ZN21QNetworkAccessBackend11readPointerEv(
    QNetworkAccessBackend *self) {
  return new QByteArrayView(self->QNetworkAccessBackend::readPointer());
}

//  void QNetworkAccessBackend::advanceReadPointer(qint64 distance)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QNetworkAccessBackend18advanceReadPointerEx(
    QNetworkAccessBackend *self,
    qint64 distance) {
  self->QNetworkAccessBackend::advanceReadPointer(distance);
}

//  qint64 QNetworkAccessBackend::read(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN21QNetworkAccessBackend4readEPcx(
    QNetworkAccessBackend *self,
    char *data,
    qint64 maxlen) {
  return self->QNetworkAccessBackend::read(data, maxlen);
}

//  bool QNetworkAccessBackend::wantToRead()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN21QNetworkAccessBackend10wantToReadEv(
    QNetworkAccessBackend *self) {
  return self->QNetworkAccessBackend::wantToRead();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QNetworkAccessBackend::ignoreSslErrors(const QList<QSslError>
//      &errors)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QNetworkAccessBackend15ignoreSslErrorsERK5QListI9QSslErrorE(
    QNetworkAccessBackend *self,
    const QList<QSslError> *errors) {
  self->QNetworkAccessBackend::ignoreSslErrors(*errors);
}
