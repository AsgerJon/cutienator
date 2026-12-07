//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/commonutils_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/commonutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  CommonUtils::~CommonUtils()
extern "C" Q_DECL_EXPORT
void ritual_ZN11CommonUtilsD1Ev(CommonUtils *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  CommonUtils::CommonUtils()
extern "C" Q_DECL_EXPORT
CommonUtils *ritual_ZN11CommonUtilsC1Ev() {
  return new CommonUtils();
}

//  CommonUtils::CommonUtils(const CommonUtils &other)
extern "C" Q_DECL_EXPORT
CommonUtils *ritual_ZN11CommonUtilsC1ERKS_(const CommonUtils *other) {
  return new CommonUtils(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of CommonUtils, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_CommonUtils() {
  return new QMetaType(QMetaType::fromType<CommonUtils>());
}
