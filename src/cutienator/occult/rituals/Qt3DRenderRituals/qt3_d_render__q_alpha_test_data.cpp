//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qalphatest_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/qalphatest_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QAlphaTestData::~QAlphaTestData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender14QAlphaTestDataD1Ev(
    Qt3DRender::QAlphaTestData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::QAlphaTestData::QAlphaTestData()
extern "C" Q_DECL_EXPORT
Qt3DRender::QAlphaTestData *ritual_ZN10Qt3DRender14QAlphaTestDataC1Ev() {
  return new Qt3DRender::QAlphaTestData();
}

//  Qt3DRender::QAlphaTestData::QAlphaTestData(const
//      Qt3DRender::QAlphaTestData &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QAlphaTestData *ritual_ZN10Qt3DRender14QAlphaTestDataC1ERKS0_(
    const Qt3DRender::QAlphaTestData *other) {
  return new Qt3DRender::QAlphaTestData(*other);
}

//  reads the data member QAlphaTest::AlphaFunction
//      Qt3DRender::QAlphaTestData::alphaFunction
extern "C" Q_DECL_EXPORT
Qt3DRender::QAlphaTest::AlphaFunction ritual_get_10Qt3DRender14QAlphaTestData13alphaFunction(
    Qt3DRender::QAlphaTestData *self) {
  return self->alphaFunction;
}

//  writes the data member QAlphaTest::AlphaFunction
//      Qt3DRender::QAlphaTestData::alphaFunction
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender14QAlphaTestData13alphaFunction(
    Qt3DRender::QAlphaTestData *self,
    Qt3DRender::QAlphaTest::AlphaFunction value) {
  self->alphaFunction = value;
}

//  reads the data member float Qt3DRender::QAlphaTestData::referenceValue
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender14QAlphaTestData14referenceValue(
    Qt3DRender::QAlphaTestData *self) {
  return self->referenceValue;
}

//  writes the data member float Qt3DRender::QAlphaTestData::referenceValue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender14QAlphaTestData14referenceValue(
    Qt3DRender::QAlphaTestData *self,
    float value) {
  self->referenceValue = value;
}
