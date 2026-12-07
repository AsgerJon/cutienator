//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphsWidgets/6.12.0/QtGraphsWidgets/private/q3dbarswidgetitem_p.h, Qt
//  6.12.0. Edited by hand on 2026-11-25: the private header of
//  QQuickGraphsItem is included first, as the destructor of the
//  unique_ptr member needs the complete type. Kept as it is when the
//  generator runs again.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphsWidgets/qgraphswidgetsglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(graphs_3d_bars3d)
#include <QtCore/private/qglobal_p.h>
#include <QtGraphs/private/qquickgraphsitem_p.h>
#include <QtGraphsWidgets/q3dbarswidgetitem.h>
#include <QtGraphsWidgets/QtGraphsWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphsWidgets/private/q3dbarswidgetitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Q3DBarsWidgetItem *Q3DBarsWidgetItemPrivate::q_func()
extern "C" Q_DECL_EXPORT
Q3DBarsWidgetItem *ritual_ZN24Q3DBarsWidgetItemPrivate6q_funcEv(
    Q3DBarsWidgetItemPrivate *self) {
  return self->q_func();
}

//  const Q3DBarsWidgetItem *Q3DBarsWidgetItemPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Q3DBarsWidgetItem *ritual_ZNK24Q3DBarsWidgetItemPrivate6q_funcEv(
    const Q3DBarsWidgetItemPrivate *self) {
  return self->q_func();
}

//  Q3DBarsWidgetItemPrivate::Q3DBarsWidgetItemPrivate()
extern "C" Q_DECL_EXPORT
Q3DBarsWidgetItemPrivate *ritual_ZN24Q3DBarsWidgetItemPrivateC1Ev() {
  return new Q3DBarsWidgetItemPrivate();
}

#endif  // QT_CONFIG(graphs_3d_bars3d)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphs_3d_bars3d)

//  the QMetaType of Q3DBarsWidgetItemPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Q3DBarsWidgetItemPrivate() {
  return new QMetaType(QMetaType::fromType<Q3DBarsWidgetItemPrivate>());
}

#endif  // QT_CONFIG(graphs_3d_bars3d)
