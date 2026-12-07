//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/formbuilderextra_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/formbuilderextra_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/formbuilderextra_p.h>
#include <QtDesigner/abstractformbuilder.h>
#include <QtDesigner/private/properties_p.h>
#include <QtDesigner/private/resourcebuilder_p.h>
#include <QtDesigner/private/textbuilder_p.h>
#include <QtDesigner/private/ui4_p.h>
#include <QtWidgets/qlabel.h>
#include <QtWidgets/qboxlayout.h>
#include <QtWidgets/qgridlayout.h>
#if QT_CONFIG(fontcombobox)
#  include <QtWidgets/qfontcombobox.h>
#endif
#include <QtCore/qvariant.h>
#include <QtCore/qdebug.h>
#include <QtCore/qtextstream.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qversionnumber.h>
#include <climits>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qttools/src/designer/src/lib/uilib/formbuilderextra.cpp, line 40, as _ZN17QFormBuilderExtra16CustomWidgetDataC1Ev
inline QFormBuilderExtra::CustomWidgetData::CustomWidgetData() = default;

//  from ../qttools/src/designer/src/lib/uilib/formbuilderextra.cpp, line 42, as _ZN17QFormBuilderExtra16CustomWidgetDataC1EPK15DomCustomWidget
inline QFormBuilderExtra::CustomWidgetData::CustomWidgetData(const DomCustomWidget *dcw) :
    addPageMethod(dcw->elementAddPageMethod()),
    baseClass(dcw->elementExtends()),
    isContainer(dcw->hasElementContainer() && dcw->elementContainer() != 0)
{
}
//  -----------------------------------------------------------------------

//  QFormBuilderExtra::CustomWidgetData::CustomWidgetData()
extern "C" Q_DECL_EXPORT
QFormBuilderExtra::CustomWidgetData *ritual_ZN17QFormBuilderExtra16CustomWidgetDataC1Ev() {
  return new QFormBuilderExtra::CustomWidgetData();
}

//  QFormBuilderExtra::CustomWidgetData::CustomWidgetData(const
//      DomCustomWidget *dc)
extern "C" Q_DECL_EXPORT
QFormBuilderExtra::CustomWidgetData *ritual_ZN17QFormBuilderExtra16CustomWidgetDataC1EPK15DomCustomWidget(
    const DomCustomWidget *dc) {
  return new QFormBuilderExtra::CustomWidgetData(dc);
}

//  QFormBuilderExtra::CustomWidgetData::~CustomWidgetData()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtra16CustomWidgetDataD1Ev(
    QFormBuilderExtra::CustomWidgetData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QFormBuilderExtra::CustomWidgetData::CustomWidgetData(const
//      QFormBuilderExtra::CustomWidgetData &other)
extern "C" Q_DECL_EXPORT
QFormBuilderExtra::CustomWidgetData *ritual_ZN17QFormBuilderExtra16CustomWidgetDataC1ERKS0_(
    const QFormBuilderExtra::CustomWidgetData *other) {
  return new QFormBuilderExtra::CustomWidgetData(*other);
}

//  reads the data member QString
//      QFormBuilderExtra::CustomWidgetData::addPageMethod
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QFormBuilderExtra16CustomWidgetData13addPageMethod(
    QFormBuilderExtra::CustomWidgetData *self) {
  return new QString(self->addPageMethod);
}

//  writes the data member QString
//      QFormBuilderExtra::CustomWidgetData::addPageMethod
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra16CustomWidgetData13addPageMethod(
    QFormBuilderExtra::CustomWidgetData *self,
    const QString *value) {
  self->addPageMethod = *value;
}

//  reads the data member QString QFormBuilderExtra::CustomWidgetData::script
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QFormBuilderExtra16CustomWidgetData6script(
    QFormBuilderExtra::CustomWidgetData *self) {
  return new QString(self->script);
}

//  writes the data member QString
//      QFormBuilderExtra::CustomWidgetData::script
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra16CustomWidgetData6script(
    QFormBuilderExtra::CustomWidgetData *self,
    const QString *value) {
  self->script = *value;
}

//  reads the data member QString
//      QFormBuilderExtra::CustomWidgetData::baseClass
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QFormBuilderExtra16CustomWidgetData9baseClass(
    QFormBuilderExtra::CustomWidgetData *self) {
  return new QString(self->baseClass);
}

//  writes the data member QString
//      QFormBuilderExtra::CustomWidgetData::baseClass
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra16CustomWidgetData9baseClass(
    QFormBuilderExtra::CustomWidgetData *self,
    const QString *value) {
  self->baseClass = *value;
}

//  reads the data member bool
//      QFormBuilderExtra::CustomWidgetData::isContainer
extern "C" Q_DECL_EXPORT
bool ritual_get_17QFormBuilderExtra16CustomWidgetData11isContainer(
    QFormBuilderExtra::CustomWidgetData *self) {
  return self->isContainer;
}

//  writes the data member bool
//      QFormBuilderExtra::CustomWidgetData::isContainer
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra16CustomWidgetData11isContainer(
    QFormBuilderExtra::CustomWidgetData *self,
    bool value) {
  self->isContainer = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFormBuilderExtra::CustomWidgetData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFormBuilderExtra_CustomWidgetData() {
  return new QMetaType(QMetaType::fromType<QFormBuilderExtra::CustomWidgetData>());
}
