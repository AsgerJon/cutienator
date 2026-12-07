//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qoperatingsystemversion.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0) && !defined(QT_BOOTSTRAPPED) && !defined(Q_QDOC)
#include <QtCore/qoperatingsystemversion.h>
#include <QtCore/QOperatingSystemVersion>

//  QOperatingSystemVersion::QOperatingSystemVersion(const
//      QOperatingSystemVersionBase &osversion)
extern "C" Q_DECL_EXPORT
QOperatingSystemVersion *ritual_ZN23QOperatingSystemVersionC1ERK27QOperatingSystemVersionBase(
    const QOperatingSystemVersionBase *osversion) {
  return new QOperatingSystemVersion(*osversion);
}

//  QOperatingSystemVersion::QOperatingSystemVersion(OSType osType, int
//      vmajor, int vminor, int vmicro)
extern "C" Q_DECL_EXPORT
QOperatingSystemVersion *ritual_ZN23QOperatingSystemVersionC1ENS_6OSTypeEiii(
    QOperatingSystemVersion::OSType osType,
    int vmajor,
    int vminor,
    int vmicro) {
  return new QOperatingSystemVersion(osType, vmajor, vminor, vmicro);
}

//  QOperatingSystemVersion QOperatingSystemVersion::current()
extern "C" Q_DECL_EXPORT
QOperatingSystemVersion *ritual_ZN23QOperatingSystemVersion7currentEv() {
  return new QOperatingSystemVersion(QOperatingSystemVersion::current());
}

//  OSType QOperatingSystemVersion::currentType()
extern "C" Q_DECL_EXPORT
QOperatingSystemVersion::OSType ritual_ZN23QOperatingSystemVersion11currentTypeEv() {
  return QOperatingSystemVersion::currentType();
}

//  OSType QOperatingSystemVersion::type() const
extern "C" Q_DECL_EXPORT
QOperatingSystemVersion::OSType ritual_ZNK23QOperatingSystemVersion4typeEv(
    const QOperatingSystemVersion *self) {
  return self->type();
}

//  bool QOperatingSystemVersion::isAnyOfType(std::initializer_list<OSType>
//      types) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QOperatingSystemVersion11isAnyOfTypeESt16initializer_listINS_6OSTypeEE(
    const QOperatingSystemVersion *self,
    const std::initializer_list<QOperatingSystemVersion::OSType> *types) {
  return self->isAnyOfType(*types);
}

//  QOperatingSystemVersion::QOperatingSystemVersion()
extern "C" Q_DECL_EXPORT
QOperatingSystemVersion *ritual_ZN23QOperatingSystemVersionC1Ev() {
  return new QOperatingSystemVersion();
}

//  QOperatingSystemVersion::~QOperatingSystemVersion()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QOperatingSystemVersionD1Ev(QOperatingSystemVersion *self) {
  delete self;
}

#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0) && !defined(QT_BOOTSTRAPPED) && !defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0) && !defined(QT_BOOTSTRAPPED) && !defined(Q_QDOC)

//  QOperatingSystemVersion::QOperatingSystemVersion(const
//      QOperatingSystemVersion &other)
extern "C" Q_DECL_EXPORT
QOperatingSystemVersion *ritual_ZN23QOperatingSystemVersionC1ERKS_(
    const QOperatingSystemVersion *other) {
  return new QOperatingSystemVersion(*other);
}

#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0) && !defined(QT_BOOTSTRAPPED) && !defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0) && !defined(QT_BOOTSTRAPPED) && !defined(Q_QDOC)

//  the QMetaType of QOperatingSystemVersion, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOperatingSystemVersion() {
  return new QMetaType(QMetaType::fromType<QOperatingSystemVersion>());
}

#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0) && !defined(QT_BOOTSTRAPPED) && !defined(Q_QDOC)
