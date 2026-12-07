//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qaudiohelpers_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qaudiohelpers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QAudioHelperInternal::CatmullRomInterpolator::ResampleResult::~ResampleRe
//      sult()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAudioHelperInternal22CatmullRomInterpolator14ResampleResultD1Ev(
    QAudioHelperInternal::CatmullRomInterpolator::ResampleResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAudioHelperInternal::CatmullRomInterpolator::ResampleResult::ResampleRes
//      ult()
extern "C" Q_DECL_EXPORT
QAudioHelperInternal::CatmullRomInterpolator::ResampleResult *ritual_ZN20QAudioHelperInternal22CatmullRomInterpolator14ResampleResultC1Ev() {
  return new QAudioHelperInternal::CatmullRomInterpolator::ResampleResult();
}

//  QAudioHelperInternal::CatmullRomInterpolator::ResampleResult::ResampleRes
//      ult(const
//      QAudioHelperInternal::CatmullRomInterpolator::ResampleResult &other)
extern "C" Q_DECL_EXPORT
QAudioHelperInternal::CatmullRomInterpolator::ResampleResult *ritual_ZN20QAudioHelperInternal22CatmullRomInterpolator14ResampleResultC1ERKS1_(
    const QAudioHelperInternal::CatmullRomInterpolator::ResampleResult *other) {
  return new QAudioHelperInternal::CatmullRomInterpolator::ResampleResult(
      *other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      QAudioHelperInternal::CatmullRomInterpolator::ResampleResult, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAudioHelperInternal_CatmullRomInterpolator_ResampleResult() {
  return new QMetaType(QMetaType::fromType<QAudioHelperInternal::CatmullRomInterpolator::ResampleResult>());
}
