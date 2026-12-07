//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/qcanbusfactory.h, Qt 6.12.0. Changes made here are lost.
#include <QtSerialBus/qcanbusfactory.h>
#include <QtCore/qstring.h>
#include <QtSerialBus/qcanbusdeviceinfo.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QCanBusFactory that Python can take functions over in. Every QCanBusFactory
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQCanBusFactoryCall0)(const void *, const QString *, QString *, int *);
typedef const QList<QCanBusDeviceInfo> * (*CuteQCanBusFactoryCall1)(const void *, QString *, int *);
class CuteQCanBusFactory : public QCanBusFactory {
public:
  using QCanBusFactory::QCanBusFactory;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK14QCanBusFactory12createDeviceERK7QStringPS0_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QCanBusFactory16availableDevicesEP7QString")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  QCanBusDevice *QCanBusFactory::createDevice(const QString
  //      &interfaceName, QString *errorMessage) const
  QCanBusDevice *createDevice(
      const QString &interfaceName,
      QString *errorMessage) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQCanBusFactoryCall0 cuteCall = reinterpret_cast<CuteQCanBusFactoryCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &interfaceName, errorMessage, &cuteHandled);
      if (cuteHandled) return static_cast<QCanBusDevice *>(cuteGiven);
    }
    return nullptr;
  }

  //  QList<QCanBusDeviceInfo> QCanBusFactory::availableDevices(QString
  //      *errorMessage) const
  QList<QCanBusDeviceInfo> availableDevices(
      QString *errorMessage) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQCanBusFactoryCall1 cuteCall = reinterpret_cast<CuteQCanBusFactoryCall1>(taken[1]);
      const QList<QCanBusDeviceInfo> * cuteGiven = cuteCall(this, errorMessage, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<QCanBusDeviceInfo>();
  }
};

//  QCanBusDevice *QCanBusFactory::createDevice(const QString &interfaceName,
//      QString *errorMessage) const
extern "C" Q_DECL_EXPORT
QCanBusDevice *ritual_ZNK14QCanBusFactory12createDeviceERK7QStringPS0_(
    const QCanBusFactory *self,
    const QString *interfaceName,
    QString *errorMessage) {
  return self->createDevice(*interfaceName, errorMessage);
}

//  QList<QCanBusDeviceInfo> QCanBusFactory::availableDevices(QString
//      *errorMessage) const
extern "C" Q_DECL_EXPORT
QList<QCanBusDeviceInfo> *ritual_ZNK14QCanBusFactory16availableDevicesEP7QString(
    const QCanBusFactory *self,
    QString *errorMessage) {
  return new QList<QCanBusDeviceInfo>(self->availableDevices(errorMessage));
}

//  QCanBusFactory::~QCanBusFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QCanBusFactoryD1Ev(QCanBusFactory *self) {
  delete self;
}

//  a Python function taken by a CuteQCanBusFactory, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCanBusFactory(
    QCanBusFactory *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCanBusFactory *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QCanBusFactory::QCanBusFactory()
extern "C" Q_DECL_EXPORT
QCanBusFactory *ritual_ZN14QCanBusFactoryC1Ev() {
  return new CuteQCanBusFactory();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanBusFactory, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanBusFactory() {
  return new QMetaType(QMetaType::fromType<QCanBusFactory>());
}
