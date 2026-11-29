//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DQuick/6.12.0/Qt3DQuick/private/qt3dquickforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuick/6.12.0/Qt3DQuick/private/qt3dquick_global_p.h>
#include <Qt3DQuick/Qt3DQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuick/6.12.0/Qt3DQuick/private/qt3dquickforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void Qt3DCore::Quick::QJointForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Quick13QJointForeign20qt_qmlMarker_foreignEv(
    Qt3DCore::Quick::QJointForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void Qt3DCore::Quick::QJointForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Quick13QJointForeign21qt_qmlMarker_extendedEv(
    Qt3DCore::Quick::QJointForeign *self) {
  self->qt_qmlMarker_extended();
}

//  Qt3DCore::Quick::QJointForeign::~QJointForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Quick13QJointForeignD1Ev(
    Qt3DCore::Quick::QJointForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DCore::Quick::QJointForeign::QJointForeign()
extern "C" Q_DECL_EXPORT
Qt3DCore::Quick::QJointForeign *ritual_ZN8Qt3DCore5Quick13QJointForeignC1Ev() {
  return new Qt3DCore::Quick::QJointForeign();
}

//  Qt3DCore::Quick::QJointForeign::QJointForeign(const
//      Qt3DCore::Quick::QJointForeign &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::Quick::QJointForeign *ritual_ZN8Qt3DCore5Quick13QJointForeignC1ERKS1_(
    const Qt3DCore::Quick::QJointForeign *other) {
  return new Qt3DCore::Quick::QJointForeign(*other);
}
