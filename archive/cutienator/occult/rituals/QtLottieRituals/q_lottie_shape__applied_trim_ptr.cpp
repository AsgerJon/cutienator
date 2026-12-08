//  Written by dev_tooling.RitualGenerator from the records of
//  QtLottie/6.12.0/QtLottie/private/qlottieshape_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtLottie/QtLottie>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLottie/private/qlottieshape_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLottie/private/qlottieshape_p.h>
#include <QJsonArray>
#include <QJsonObject>
#include <QLoggingCategory>
#include <QtLottie/private/qlottiegroup_p.h>
#include <QtLottie/private/qlottiefill_p.h>
#include <QtLottie/private/qlottiegfill_p.h>
#include <QtLottie/private/qlottiestroke_p.h>
#include <QtLottie/private/qlottiegstroke_p.h>
#include <QtLottie/private/qlottierect_p.h>
#include <QtLottie/private/qlottieellipse_p.h>
#include <QtLottie/private/qlottiepolystar_p.h>
#include <QtLottie/private/qlottieround_p.h>
#include <QtLottie/private/qlottietrimpath_p.h>
#include <QtLottie/private/qlottieshapetransform_p.h>
#include <QtLottie/private/qlottiefreeformshape_p.h>
#include <QtLottie/private/qlottierepeater_p.h>
#include <QtLottie/private/qlottieconstants_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlottie/src/lottie/qlottieshape.cpp, line 28, as _ZN12QLottieShape14AppliedTrimPtrC1Ev
inline QLottieShape::AppliedTrimPtr::AppliedTrimPtr() = default;

//  from ../qtlottie/src/lottie/qlottieshape.cpp, line 30, as _ZN12QLottieShape14AppliedTrimPtrD1Ev
inline QLottieShape::AppliedTrimPtr::~AppliedTrimPtr()
{
    if (m_appliedTrim.tag() == OwnsAppliedTrim::Yes)
        delete m_appliedTrim.data();
}

//  from ../qtlottie/src/lottie/qlottieshape.cpp, line 36, as _ZN12QLottieShape14AppliedTrimPtr5resetEP15QLottieTrimPathNS_15OwnsAppliedTrimE
inline void QLottieShape::AppliedTrimPtr::reset(QLottieTrimPath *appliedTrim, OwnsAppliedTrim owns)
{
    if (appliedTrim == m_appliedTrim.data() && m_appliedTrim.tag() == owns)
        return;

    if (m_appliedTrim.tag() == OwnsAppliedTrim::Yes) {
        if (m_appliedTrim.data() == appliedTrim) {
            // If you set the same appliedTrim again but remove the ownership, we have to delete
            // the appliedTrim. What is left then is a nullptr.
            appliedTrim = nullptr;
        }

        delete m_appliedTrim.data();
    }

    m_appliedTrim = appliedTrim;
    m_appliedTrim.setTag(owns);
}

//  from ../qtlottie/src/lottie/qlottieshape.cpp, line 55, as _ZNK12QLottieShape14AppliedTrimPtr4dataEv
inline QLottieTrimPath *QLottieShape::AppliedTrimPtr::data() const
{
    return m_appliedTrim.data();
}

//  from ../qtlottie/src/lottie/qlottieshape.cpp, line 60, as _ZNK12QLottieShape14AppliedTrimPtr4ownsEv
inline bool QLottieShape::AppliedTrimPtr::owns() const
{
    return m_appliedTrim.tag() == OwnsAppliedTrim::Yes;
}
//  -----------------------------------------------------------------------

//  QLottieShape::AppliedTrimPtr::AppliedTrimPtr()
extern "C" Q_DECL_EXPORT
QLottieShape::AppliedTrimPtr *ritual_ZN12QLottieShape14AppliedTrimPtrC1Ev() {
  return new QLottieShape::AppliedTrimPtr();
}

//  QLottieShape::AppliedTrimPtr::~AppliedTrimPtr()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLottieShape14AppliedTrimPtrD1Ev(
    QLottieShape::AppliedTrimPtr *self) {
  delete self;
}

//  void QLottieShape::AppliedTrimPtr::reset(QLottieTrimPath *appliedTrim,
//      OwnsAppliedTrim owns)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLottieShape14AppliedTrimPtr5resetEP15QLottieTrimPathNS_15OwnsAppliedTrimE(
    QLottieShape::AppliedTrimPtr *self,
    QLottieTrimPath *appliedTrim,
    QLottieShape::OwnsAppliedTrim owns) {
  self->reset(appliedTrim, owns);
}

//  QLottieTrimPath *QLottieShape::AppliedTrimPtr::data() const
extern "C" Q_DECL_EXPORT
QLottieTrimPath *ritual_ZNK12QLottieShape14AppliedTrimPtr4dataEv(
    const QLottieShape::AppliedTrimPtr *self) {
  return self->data();
}

//  bool QLottieShape::AppliedTrimPtr::owns() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QLottieShape14AppliedTrimPtr4ownsEv(
    const QLottieShape::AppliedTrimPtr *self) {
  return self->owns();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLottieShape::AppliedTrimPtr, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLottieShape_AppliedTrimPtr() {
  return new QMetaType(QMetaType::fromType<QLottieShape::AppliedTrimPtr>());
}
