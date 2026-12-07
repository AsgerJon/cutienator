//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/coresettings_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/coresettings_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/coresettings_p.h>
#include <Qt3DCore/private/qcoreaspect_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/core/aspect/coresettings.cpp, line 29, as _ZN8Qt3DCore19CoreSettingsFunctorC1EPNS_11QCoreAspectE
namespace Qt3DCore {
inline CoreSettingsFunctor::CoreSettingsFunctor(QCoreAspect *aspect)
    : m_aspect(aspect)
    , m_settings(nullptr)
{
}
}  // namespace Qt3DCore

//  from ../qt3d/src/core/aspect/coresettings.cpp, line 35, as _ZNK8Qt3DCore19CoreSettingsFunctor6createENS_7QNodeIdE
namespace Qt3DCore {
inline Qt3DCore::QBackendNode *CoreSettingsFunctor::create(Qt3DCore::QNodeId) const
{
    if (m_settings != nullptr) {
        qWarning() << "Core settings already exists";
        return nullptr;
    }

    m_settings = new CoreSettings;
    m_settings->setAspect(m_aspect);
    return m_settings;
}
}  // namespace Qt3DCore

//  from ../qt3d/src/core/aspect/coresettings.cpp, line 47, as _ZNK8Qt3DCore19CoreSettingsFunctor3getENS_7QNodeIdE
namespace Qt3DCore {
inline Qt3DCore::QBackendNode *CoreSettingsFunctor::get(Qt3DCore::QNodeId id) const
{
    Q_UNUSED(id);
    return m_settings;
}
}  // namespace Qt3DCore

//  from ../qt3d/src/core/aspect/coresettings.cpp, line 53, as _ZNK8Qt3DCore19CoreSettingsFunctor7destroyENS_7QNodeIdE
namespace Qt3DCore {
inline void CoreSettingsFunctor::destroy(Qt3DCore::QNodeId id) const
{
    Q_UNUSED(id);
    delete m_settings;
    m_settings = nullptr;
}
}  // namespace Qt3DCore
//  -----------------------------------------------------------------------

//  Qt3DCore::CoreSettingsFunctor::CoreSettingsFunctor(QCoreAspect *aspect)
extern "C" Q_DECL_EXPORT
Qt3DCore::CoreSettingsFunctor *ritual_ZN8Qt3DCore19CoreSettingsFunctorC1EPNS_11QCoreAspectE(
    Qt3DCore::QCoreAspect *aspect) {
  return new Qt3DCore::CoreSettingsFunctor(aspect);
}

//  Qt3DCore::QBackendNode
//      *Qt3DCore::CoreSettingsFunctor::create(Qt3DCore::QNodeId id) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_ZNK8Qt3DCore19CoreSettingsFunctor6createENS_7QNodeIdE(
    const Qt3DCore::CoreSettingsFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->create(*id);
}

//  Qt3DCore::QBackendNode
//      *Qt3DCore::CoreSettingsFunctor::get(Qt3DCore::QNodeId id) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_ZNK8Qt3DCore19CoreSettingsFunctor3getENS_7QNodeIdE(
    const Qt3DCore::CoreSettingsFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->get(*id);
}

//  void Qt3DCore::CoreSettingsFunctor::destroy(Qt3DCore::QNodeId id) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK8Qt3DCore19CoreSettingsFunctor7destroyENS_7QNodeIdE(
    const Qt3DCore::CoreSettingsFunctor *self,
    const Qt3DCore::QNodeId *id) {
  self->destroy(*id);
}

//  Qt3DCore::CoreSettingsFunctor::~CoreSettingsFunctor()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore19CoreSettingsFunctorD1Ev(
    Qt3DCore::CoreSettingsFunctor *self) {
  delete self;
}

//  Qt3DCore::QBackendNode
//      *Qt3DCore::CoreSettingsFunctor::create(Qt3DCore::QNodeId id) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_own_ZNK8Qt3DCore19CoreSettingsFunctor6createENS_7QNodeIdE(
    const Qt3DCore::CoreSettingsFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->Qt3DCore::CoreSettingsFunctor::create(*id);
}

//  Qt3DCore::QBackendNode
//      *Qt3DCore::CoreSettingsFunctor::get(Qt3DCore::QNodeId id) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_own_ZNK8Qt3DCore19CoreSettingsFunctor3getENS_7QNodeIdE(
    const Qt3DCore::CoreSettingsFunctor *self,
    const Qt3DCore::QNodeId *id) {
  return self->Qt3DCore::CoreSettingsFunctor::get(*id);
}

//  void Qt3DCore::CoreSettingsFunctor::destroy(Qt3DCore::QNodeId id) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK8Qt3DCore19CoreSettingsFunctor7destroyENS_7QNodeIdE(
    const Qt3DCore::CoreSettingsFunctor *self,
    const Qt3DCore::QNodeId *id) {
  self->Qt3DCore::CoreSettingsFunctor::destroy(*id);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DCore::CoreSettingsFunctor::CoreSettingsFunctor(const
//      Qt3DCore::CoreSettingsFunctor &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::CoreSettingsFunctor *ritual_ZN8Qt3DCore19CoreSettingsFunctorC1ERKS0_(
    const Qt3DCore::CoreSettingsFunctor *other) {
  return new Qt3DCore::CoreSettingsFunctor(*other);
}

//  reads the data member QCoreAspect *
//      Qt3DCore::CoreSettingsFunctor::m_aspect
extern "C" Q_DECL_EXPORT
Qt3DCore::QCoreAspect *ritual_get_8Qt3DCore19CoreSettingsFunctor8m_aspect(
    Qt3DCore::CoreSettingsFunctor *self) {
  return self->m_aspect;
}

//  writes the data member QCoreAspect *
//      Qt3DCore::CoreSettingsFunctor::m_aspect
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore19CoreSettingsFunctor8m_aspect(
    Qt3DCore::CoreSettingsFunctor *self,
    Qt3DCore::QCoreAspect *value) {
  self->m_aspect = value;
}

//  reads the data member CoreSettings *
//      Qt3DCore::CoreSettingsFunctor::m_settings
extern "C" Q_DECL_EXPORT
Qt3DCore::CoreSettings *ritual_get_8Qt3DCore19CoreSettingsFunctor10m_settings(
    Qt3DCore::CoreSettingsFunctor *self) {
  return self->m_settings;
}

//  writes the data member CoreSettings *
//      Qt3DCore::CoreSettingsFunctor::m_settings
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore19CoreSettingsFunctor10m_settings(
    Qt3DCore::CoreSettingsFunctor *self,
    Qt3DCore::CoreSettings *value) {
  self->m_settings = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::CoreSettingsFunctor, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_CoreSettingsFunctor() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::CoreSettingsFunctor>());
}
