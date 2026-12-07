//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickInput
//  /6.12.0/Qt3DQuickInput/private/qt3dquickinputnodefactory_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickInput/private/qt3dquickinput_global_p.h>
#include <Qt3DQuickInput/Qt3DQuickInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickInput/private/qt3dquickinputnodefactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickInput/private/qt3dquickinputnodefactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/quick3d/quick3dinput/qt3dquickinputnodefactory.cpp, line 17, as _ZN9Qt3DInput21QuickInputNodeFactory12registerTypeEPKcS2_ii
namespace Qt3DInput {
inline void QuickInputNodeFactory::registerType(const char *className, const char *quickName, int major, int minor)
{
    m_types.insert(className, Type(quickName, major, minor));
}
}  // namespace Qt3DInput
//  -----------------------------------------------------------------------

//  Qt3DCore::QNode *Qt3DInput::QuickInputNodeFactory::createNode(const char
//      *type)
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode *ritual_ZN9Qt3DInput21QuickInputNodeFactory10createNodeEPKc(
    Qt3DInput::QuickInputNodeFactory *self,
    const char *type) {
  return self->createNode(type);
}

//  void Qt3DInput::QuickInputNodeFactory::registerType(const char
//      *className, const char *quickName, int major, int minor)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput21QuickInputNodeFactory12registerTypeEPKcS2_ii(
    Qt3DInput::QuickInputNodeFactory *self,
    const char *className,
    const char *quickName,
    int major,
    int minor) {
  self->registerType(className, quickName, major, minor);
}

//  Qt3DInput::QuickInputNodeFactory::~QuickInputNodeFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput21QuickInputNodeFactoryD1Ev(
    Qt3DInput::QuickInputNodeFactory *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/quick3d/quick3dinput/qt3dquickinputnodefactory.cpp, line 22, as _ZN9Qt3DInput21QuickInputNodeFactory10createNodeEPKc
namespace Qt3DInput {
inline Qt3DCore::QNode *QuickInputNodeFactory::createNode(const char *type)
{
    if (!m_types.contains(type))
        return nullptr;

    Type &typeInfo(m_types[type]);

    if (!typeInfo.resolved) {
        typeInfo.resolved = true;
        typeInfo.t = QQmlMetaType::qmlType(QString::fromLatin1(typeInfo.quickName), QTypeRevision::fromVersion(typeInfo.version.first, typeInfo.version.second));
    }

    return typeInfo.t.isValid() ? qobject_cast<Qt3DCore::QNode *>(typeInfo.t.create()) : nullptr;
}
}  // namespace Qt3DInput

//  -----------------------------------------------------------------------

//  Qt3DInput::QuickInputNodeFactory::QuickInputNodeFactory()
extern "C" Q_DECL_EXPORT
Qt3DInput::QuickInputNodeFactory *ritual_ZN9Qt3DInput21QuickInputNodeFactoryC1Ev() {
  return new Qt3DInput::QuickInputNodeFactory();
}

//  Qt3DInput::QuickInputNodeFactory::QuickInputNodeFactory(const
//      Qt3DInput::QuickInputNodeFactory &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::QuickInputNodeFactory *ritual_ZN9Qt3DInput21QuickInputNodeFactoryC1ERKS0_(
    const Qt3DInput::QuickInputNodeFactory *other) {
  return new Qt3DInput::QuickInputNodeFactory(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QuickInputNodeFactory, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QuickInputNodeFactory() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QuickInputNodeFactory>());
}
