//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qhsts_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhsts_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qstringview.h>

//  QHstsCache::HostName::HostName(const QString &n)
extern "C" Q_DECL_EXPORT
QHstsCache::HostName *ritual_ZN10QHstsCache8HostNameC1ERK7QString(
    const QString *n) {
  return new QHstsCache::HostName(*n);
}

//  QHstsCache::HostName::HostName(QStringView r)
extern "C" Q_DECL_EXPORT
QHstsCache::HostName *ritual_ZN10QHstsCache8HostNameC1E11QStringView(
    const QString *r) {
  return new QHstsCache::HostName(QStringView(*r));
}

//  bool QHstsCache::HostName::operator<(const HostName &rhs) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QHstsCache8HostNameltERKS0_(
    const QHstsCache::HostName *self,
    const QHstsCache::HostName *rhs) {
  return self->operator<(*rhs);
}

//  reads the data member QString QHstsCache::HostName::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_10QHstsCache8HostName4name(QHstsCache::HostName *self) {
  return new QString(self->name);
}

//  writes the data member QString QHstsCache::HostName::name
extern "C" Q_DECL_EXPORT
void ritual_set_10QHstsCache8HostName4name(
    QHstsCache::HostName *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QStringView QHstsCache::HostName::fragment
extern "C" Q_DECL_EXPORT
QString *ritual_get_10QHstsCache8HostName8fragment(
    QHstsCache::HostName *self) {
  return new QString(self->fragment.toString());
}

//  writes the data member QStringView QHstsCache::HostName::fragment
extern "C" Q_DECL_EXPORT
void ritual_set_10QHstsCache8HostName8fragment(
    QHstsCache::HostName *self,
    const QString *value) {
  self->fragment = QStringView(*value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QHstsCache::HostName::~HostName()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QHstsCache8HostNameD1Ev(QHstsCache::HostName *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHstsCache::HostName, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHstsCache_HostName() {
  return new QMetaType(QMetaType::fromType<QHstsCache::HostName>());
}
