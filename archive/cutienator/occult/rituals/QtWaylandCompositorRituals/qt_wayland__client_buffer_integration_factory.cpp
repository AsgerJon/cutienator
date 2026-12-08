//  Written by hand on 2026-11-25 from
//  QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwlclientbufferintegrationfactory_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  Qt builds the class under QT_CONFIG(opengl), as its CMakeLists.txt
//  says.
#include <QtGui/qtguiglobal.h>
#include <QtWaylandCompositor/qtwaylandcompositorglobal.h>
#if QT_CONFIG(opengl)
#include <QtWaylandCompositor/private/qwlclientbufferintegrationfactory_p.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QStringList QtWayland::ClientBufferIntegrationFactory::keys()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN9QtWayland30ClientBufferIntegrationFactory4keysEv() {
  return new QList<QString>(
      QtWayland::ClientBufferIntegrationFactory::keys());
}

//  ClientBufferIntegration
//      *QtWayland::ClientBufferIntegrationFactory::create(const QString
//      &name, const QStringList &args)
extern "C" Q_DECL_EXPORT
QtWayland::ClientBufferIntegration *ritual_ZN9QtWayland30ClientBufferIntegrationFactory6createERK7QStringRK5QListIS1_E(
    const QString *name,
    const QList<QString> *args) {
  return QtWayland::ClientBufferIntegrationFactory::create(*name, *args);
}

//  QtWayland::ClientBufferIntegrationFactory::~ClientBufferIntegrationFactor
//      y()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtWayland30ClientBufferIntegrationFactoryD1Ev(
    QtWayland::ClientBufferIntegrationFactory *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)
#include <QtWaylandCompositor/QtWaylandCompositor>

//  QtWayland::ClientBufferIntegrationFactory::ClientBufferIntegrationFactory
//      ()
extern "C" Q_DECL_EXPORT
QtWayland::ClientBufferIntegrationFactory *ritual_ZN9QtWayland30ClientBufferIntegrationFactoryC1Ev() {
  return new QtWayland::ClientBufferIntegrationFactory();
}

//  QtWayland::ClientBufferIntegrationFactory::ClientBufferIntegrationFactory
//      (const QtWayland::ClientBufferIntegrationFactory &other)
extern "C" Q_DECL_EXPORT
QtWayland::ClientBufferIntegrationFactory *ritual_ZN9QtWayland30ClientBufferIntegrationFactoryC1ERKS0_(
    const QtWayland::ClientBufferIntegrationFactory *other) {
  return new QtWayland::ClientBufferIntegrationFactory(*other);
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QtWayland::ClientBufferIntegrationFactory, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtWayland_ClientBufferIntegrationFactory() {
  return new QMetaType(QMetaType::fromType<QtWayland::ClientBufferIntegrationFactory>());
}

#endif  // QT_CONFIG(opengl)
