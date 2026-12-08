//  Written by hand on 2026-11-25 from
//  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickframe_p_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  The class declares no member of its own: its body is empty, and it
//  adds no virtual function. Its constructor and destructor are the
//  implicit ones, which Qt's library carries under no name of this
//  class. Nothing is written, so there are no rituals and no rows.
//  The header 'qquickframe_p.h' is included before 'qquickframe_p_p.h'
//  because the latter pulls in 'qquickpane_p_p.h', whose inline code
//  needs 'QQuickPane' in full.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickframe_p.h>
#include <QtQuickTemplates2/private/qquickframe_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

//  QQuickFramePrivate::QQuickFramePrivate()
extern "C" Q_DECL_EXPORT
QQuickFramePrivate *ritual_ZN18QQuickFramePrivateC1Ev() {
  return new QQuickFramePrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickFramePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickFramePrivate() {
  return new QMetaType(QMetaType::fromType<QQuickFramePrivate>());
}
