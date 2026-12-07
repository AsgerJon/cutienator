//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickLayouts/6.12.0/QtQuickLayouts/private/qquickstacklayout_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuickLayouts/private/qquicklayoutglobal_p.h>
#include <QtQuickLayouts/QtQuickLayouts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickLayouts/private/qquickstacklayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSizeF &QQuickStackLayout::SizeHints::min()
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZN17QQuickStackLayout9SizeHints3minEv(
    QQuickStackLayout::SizeHints *self) {
  return &(self->min());
}

//  QSizeF &QQuickStackLayout::SizeHints::pref()
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZN17QQuickStackLayout9SizeHints4prefEv(
    QQuickStackLayout::SizeHints *self) {
  return &(self->pref());
}

//  QSizeF &QQuickStackLayout::SizeHints::max()
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZN17QQuickStackLayout9SizeHints3maxEv(
    QQuickStackLayout::SizeHints *self) {
  return &(self->max());
}

//  QQuickStackLayout::SizeHints::SizeHints()
extern "C" Q_DECL_EXPORT
QQuickStackLayout::SizeHints *ritual_ZN17QQuickStackLayout9SizeHintsC1Ev() {
  return new QQuickStackLayout::SizeHints();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuickStackLayout::SizeHints::~SizeHints()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickStackLayout9SizeHintsD1Ev(
    QQuickStackLayout::SizeHints *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickStackLayout::SizeHints, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickStackLayout_SizeHints() {
  return new QMetaType(QMetaType::fromType<QQuickStackLayout::SizeHints>());
}
