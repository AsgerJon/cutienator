//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgfrustum_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgfrustum_p.h>
#include <QtQuick3DUtils/private/qssgbounds3_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QSSGFrustum::contains(const QSSGBounds3 &box) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QSSGFrustum8containsERK11QSSGBounds3(
    const QSSGFrustum *self,
    const QSSGBounds3 *box) {
  return self->contains(*box);
}

//  QSSGFrustum::~QSSGFrustum()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSSGFrustumD1Ev(QSSGFrustum *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGFrustum::QSSGFrustum()
extern "C" Q_DECL_EXPORT
QSSGFrustum *ritual_ZN11QSSGFrustumC1Ev() {
  return new QSSGFrustum();
}

//  QSSGFrustum::QSSGFrustum(const QSSGFrustum &other)
extern "C" Q_DECL_EXPORT
QSSGFrustum *ritual_ZN11QSSGFrustumC1ERKS_(const QSSGFrustum *other) {
  return new QSSGFrustum(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGFrustum, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGFrustum() {
  return new QMetaType(QMetaType::fromType<QSSGFrustum>());
}
