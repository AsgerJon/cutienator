//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgcontextplugin_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgcontextplugin_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qimage.h>
#include <cstring>

//  A QSGContextFactoryInterface that Python can take functions over in. Every QSGContextFactoryInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQSGContextFactoryInterfaceCall0)(const void *, const QString *, int *);
typedef int (*CuteQSGContextFactoryInterfaceCall1)(const void *, const QString *, int *);
typedef void * (*CuteQSGContextFactoryInterfaceCall2)(const void *, const QImage *, int *);
typedef void * (*CuteQSGContextFactoryInterfaceCall3)(const void *, int *);
typedef const QList<QString> * (*CuteQSGContextFactoryInterfaceCall4)(const void *, int *);
class CuteQSGContextFactoryInterface : public QSGContextFactoryInterface {
public:
  using QSGContextFactoryInterface::QSGContextFactoryInterface;
  void *taken[5] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK26QSGContextFactoryInterface6createERK7QString")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK26QSGContextFactoryInterface5flagsERK7QString")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QSGContextFactoryInterface29createTextureFactoryFromImageERK6QImage")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QSGContextFactoryInterface19createWindowManagerEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QFactoryInterface4keysEv")) {
      taken[4] = call;
      return true;
    }
    return false;
  }

  //  QSGContext *QSGContextFactoryInterface::create(const QString &key)
  //      const
  QSGContext *create(const QString &key) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSGContextFactoryInterfaceCall0 cuteCall = reinterpret_cast<CuteQSGContextFactoryInterfaceCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &key, &cuteHandled);
      if (cuteHandled) return static_cast<QSGContext *>(cuteGiven);
    }
    return nullptr;
  }

  //  Flags QSGContextFactoryInterface::flags(const QString &key) const
  QSGContextFactoryInterface::Flags flags(
      const QString &key) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSGContextFactoryInterfaceCall1 cuteCall = reinterpret_cast<CuteQSGContextFactoryInterfaceCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &key, &cuteHandled);
      if (cuteHandled) return QFlags<QSGContextFactoryInterface::Flag>::fromInt(cuteGiven);
    }
    return QSGContextFactoryInterface::Flags();
  }

  //  QQuickTextureFactory
  //      *QSGContextFactoryInterface::createTextureFactoryFromImage(const
  //      QImage &image)
  QQuickTextureFactory *createTextureFactoryFromImage(
      const QImage &image) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSGContextFactoryInterfaceCall2 cuteCall = reinterpret_cast<CuteQSGContextFactoryInterfaceCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &image, &cuteHandled);
      if (cuteHandled) return static_cast<QQuickTextureFactory *>(cuteGiven);
    }
    return nullptr;
  }

  //  QSGRenderLoop *QSGContextFactoryInterface::createWindowManager()
  QSGRenderLoop *createWindowManager() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSGContextFactoryInterfaceCall3 cuteCall = reinterpret_cast<CuteQSGContextFactoryInterfaceCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSGRenderLoop *>(cuteGiven);
    }
    return nullptr;
  }

  //  QStringList QFactoryInterface::keys() const
  QStringList keys() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSGContextFactoryInterfaceCall4 cuteCall = reinterpret_cast<CuteQSGContextFactoryInterfaceCall4>(taken[4]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStringList();
  }
};

//  QSGContext *QSGContextFactoryInterface::create(const QString &key) const
extern "C" Q_DECL_EXPORT
QSGContext *ritual_ZNK26QSGContextFactoryInterface6createERK7QString(
    const QSGContextFactoryInterface *self,
    const QString *key) {
  return self->create(*key);
}

//  Flags QSGContextFactoryInterface::flags(const QString &key) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QSGContextFactoryInterface5flagsERK7QString(
    const QSGContextFactoryInterface *self,
    const QString *key) {
  return static_cast<int>(self->flags(*key).toInt());
}

//  QQuickTextureFactory
//      *QSGContextFactoryInterface::createTextureFactoryFromImage(const
//      QImage &image)
extern "C" Q_DECL_EXPORT
QQuickTextureFactory *ritual_ZN26QSGContextFactoryInterface29createTextureFactoryFromImageERK6QImage(
    QSGContextFactoryInterface *self,
    const QImage *image) {
  return self->createTextureFactoryFromImage(*image);
}

//  QSGRenderLoop *QSGContextFactoryInterface::createWindowManager()
extern "C" Q_DECL_EXPORT
QSGRenderLoop *ritual_ZN26QSGContextFactoryInterface19createWindowManagerEv(
    QSGContextFactoryInterface *self) {
  return self->createWindowManager();
}

//  a Python function taken by a CuteQSGContextFactoryInterface, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGContextFactoryInterface(
    QSGContextFactoryInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGContextFactoryInterface *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSGContextFactoryInterface::QSGContextFactoryInterface()
extern "C" Q_DECL_EXPORT
QSGContextFactoryInterface *ritual_ZN26QSGContextFactoryInterfaceC1Ev() {
  return new CuteQSGContextFactoryInterface();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGContextFactoryInterface, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGContextFactoryInterface() {
  return new QMetaType(QMetaType::fromType<QSGContextFactoryInterface>());
}
