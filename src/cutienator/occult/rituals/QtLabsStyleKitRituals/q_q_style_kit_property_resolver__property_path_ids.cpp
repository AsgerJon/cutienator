//  Written by dev_tooling.RitualGenerator from the records of QtLabsStyleKit
//  /6.12.0/QtLabsStyleKit/private/qqstylekitpropertyresolver_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLabsStyleKit/private/qqstylekitglobal_p.h>
#include <QtLabsStyleKit/QtLabsStyleKit>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsStyleKit/private/qqstylekitpropertyresolver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQStyleKitPropertyResolver::PropertyPathIds::~PropertyPathIds()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQStyleKitPropertyResolver15PropertyPathIdsD1Ev(
    QQStyleKitPropertyResolver::PropertyPathIds *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsStyleKit/private/qqstylekitglobal_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/labs/stylekit/qqstylekitglobal.cpp, line 8, as _ZN14PropertyPathIdC1EN4QQSK8PropertyEjNS0_13PropertyGroupE
inline PropertyPathId::PropertyPathId(
    const QQSK::Property property,
    const PropertyPathId_t groupStart,
    QQSK::PropertyGroup subtype)
    : m_property(property)
{
    /* Each style property in StyleKit needs a unique PropertyStorageId that can be used as
     * a key in the map that stores its value. To compute such an ID, we must consider the
     * property’s full nested path, since properties like 'background.color' and
     * 'background.border.color' refer to different values.
     *
     * Because a property may have multiple values depending on the control’s state and
     * subtype, we distinguish between a property’s path ID and its storage ID. The path
     * ID represents the portion of the property path that does not vary during lookups.
     * For example, in the full path:
     *
     *     "button.pressed.indicator.up.background.color"
     *
     * the portion that is invariant is:
     *
     *     "indicator.background.color"
     *
     * The other parts of the path—such as the control type ('button'), the state ('pressed'),
     * and the subtype ('up')—are resolved dynamically by the propagation engine. During lookup,
     * the engine substitutes these components in decreasing order of specificity. For instance:
     *
     * - If the property is not found on 'button', it falls back to 'abstractButton'.
     * - If it is not found in the 'pressed' state, it falls back to 'normal'.
     * - If it is not found in the 'up' subtype, it falls back to 'indicator'.
     *
     * These varying components are prepended in sequence by the propagation engine to form
     * the final PropertyStorageId, which uniquely identifies the stored value in the map.
     *
     * Note that a property path may also include groups known as Options. These are not part
     * of the Path ID or the Storage ID; they are simply flags used by QQStyleKitPropertyResolver
     * to control how a property should be read.
     *
     * In general, the structure of a property path is:
     *
     *     control.options.states.subtype.nested_group_path.property
     *
     * However, for API convenience, subtypes are written inside the delegate they belong to.
     * For example, although the storage path is "spinBox.up.indicator.background.color", the
     * style syntax is "spinBox.indicator.up.background.color". */
    const PropertyPathId_t subtypeIndex = PropertyPathId_t(subtype)
        - PropertyPathId_t(QQSK::PropertyGroup::DelegateSubtype0);
    const PropertyPathId_t subtypeStart = subtypeIndex * subtypeStorageSpaceSize;
    m_groupStart = subtypeStart + groupStart;
}

//  -----------------------------------------------------------------------

//  QQStyleKitPropertyResolver::PropertyPathIds::PropertyPathIds()
extern "C" Q_DECL_EXPORT
QQStyleKitPropertyResolver::PropertyPathIds *ritual_ZN26QQStyleKitPropertyResolver15PropertyPathIdsC1Ev() {
  return new QQStyleKitPropertyResolver::PropertyPathIds();
}

//  QQStyleKitPropertyResolver::PropertyPathIds::PropertyPathIds(const
//      QQStyleKitPropertyResolver::PropertyPathIds &other)
extern "C" Q_DECL_EXPORT
QQStyleKitPropertyResolver::PropertyPathIds *ritual_ZN26QQStyleKitPropertyResolver15PropertyPathIdsC1ERKS0_(
    const QQStyleKitPropertyResolver::PropertyPathIds *other) {
  return new QQStyleKitPropertyResolver::PropertyPathIds(*other);
}

//  reads the data member PropertyPathId
//      QQStyleKitPropertyResolver::PropertyPathIds::property
extern "C" Q_DECL_EXPORT
PropertyPathId *ritual_get_26QQStyleKitPropertyResolver15PropertyPathIds8property(
    QQStyleKitPropertyResolver::PropertyPathIds *self) {
  return &self->property;
}

//  writes the data member PropertyPathId
//      QQStyleKitPropertyResolver::PropertyPathIds::property
extern "C" Q_DECL_EXPORT
void ritual_set_26QQStyleKitPropertyResolver15PropertyPathIds8property(
    QQStyleKitPropertyResolver::PropertyPathIds *self,
    const PropertyPathId *value) {
  self->property = *value;
}

//  reads the data member PropertyPathId
//      QQStyleKitPropertyResolver::PropertyPathIds::alternative
extern "C" Q_DECL_EXPORT
PropertyPathId *ritual_get_26QQStyleKitPropertyResolver15PropertyPathIds11alternative(
    QQStyleKitPropertyResolver::PropertyPathIds *self) {
  return &self->alternative;
}

//  writes the data member PropertyPathId
//      QQStyleKitPropertyResolver::PropertyPathIds::alternative
extern "C" Q_DECL_EXPORT
void ritual_set_26QQStyleKitPropertyResolver15PropertyPathIds11alternative(
    QQStyleKitPropertyResolver::PropertyPathIds *self,
    const PropertyPathId *value) {
  self->alternative = *value;
}

//  reads the data member PropertyPathId
//      QQStyleKitPropertyResolver::PropertyPathIds::subTypeProperty
extern "C" Q_DECL_EXPORT
PropertyPathId *ritual_get_26QQStyleKitPropertyResolver15PropertyPathIds15subTypeProperty(
    QQStyleKitPropertyResolver::PropertyPathIds *self) {
  return &self->subTypeProperty;
}

//  writes the data member PropertyPathId
//      QQStyleKitPropertyResolver::PropertyPathIds::subTypeProperty
extern "C" Q_DECL_EXPORT
void ritual_set_26QQStyleKitPropertyResolver15PropertyPathIds15subTypeProperty(
    QQStyleKitPropertyResolver::PropertyPathIds *self,
    const PropertyPathId *value) {
  self->subTypeProperty = *value;
}

//  reads the data member PropertyPathId
//      QQStyleKitPropertyResolver::PropertyPathIds::subTypeAlternative
extern "C" Q_DECL_EXPORT
PropertyPathId *ritual_get_26QQStyleKitPropertyResolver15PropertyPathIds18subTypeAlternative(
    QQStyleKitPropertyResolver::PropertyPathIds *self) {
  return &self->subTypeAlternative;
}

//  writes the data member PropertyPathId
//      QQStyleKitPropertyResolver::PropertyPathIds::subTypeAlternative
extern "C" Q_DECL_EXPORT
void ritual_set_26QQStyleKitPropertyResolver15PropertyPathIds18subTypeAlternative(
    QQStyleKitPropertyResolver::PropertyPathIds *self,
    const PropertyPathId *value) {
  self->subTypeAlternative = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQStyleKitPropertyResolver::PropertyPathIds, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQStyleKitPropertyResolver_PropertyPathIds() {
  return new QMetaType(QMetaType::fromType<QQStyleKitPropertyResolver::PropertyPathIds>());
}
