//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltypecompiler_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypecompiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypecompiler_p.h>
#include <QtQml/private/qqmlobjectcreator_p.h>
#include <QtQml/private/qqmlcustomparser_p.h>
#include <QtQml/private/qqmlvmemetaobject_p.h>
#include <QtQml/private/qqmlcomponent_p.h>
#include <QtQml/private/qqmlpropertyresolver_p.h>
#include <QtQml/private/qqmlcomponentandaliasresolver_p.h>
#include <QtQml/private/qqmlsignalnames_p.h>
#include <QtCore/qtyperevision.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/qml/qqmltypecompiler.cpp, line 174, as _ZNK16QQmlTypeCompiler8stringAtEi
inline QString QQmlTypeCompiler::stringAt(int idx) const
{
    return document->stringAt(idx);
}

//  from ../qtdeclarative/src/qml/qml/qqmltypecompiler.cpp, line 147, as _ZN16QQmlTypeCompiler11recordErrorERKN3QV412CompiledData8LocationERK7QString
inline void QQmlTypeCompiler::recordError(const QV4::CompiledData::Location &location, const QString &description)
{
    QQmlError error;
    error.setLine(qmlConvertSourceCoordinate<quint32, int>(location.line()));
    error.setColumn(qmlConvertSourceCoordinate<quint32, int>(location.column()));
    error.setDescription(description);
    error.setUrl(url());
    errors << error;
}

//  from ../qtdeclarative/src/qml/qml/qqmltypecompiler.cpp, line 280, as _ZN15QQmlCompilePassC1EP16QQmlTypeCompiler
inline QQmlCompilePass::QQmlCompilePass(QQmlTypeCompiler *typeCompiler)
    : compiler(typeCompiler)
{
}
//  -----------------------------------------------------------------------

//  QQmlCompilePass::QQmlCompilePass(QQmlTypeCompiler *typeCompiler)
extern "C" Q_DECL_EXPORT
QQmlCompilePass *ritual_ZN15QQmlCompilePassC1EP16QQmlTypeCompiler(
    QQmlTypeCompiler *typeCompiler) {
  return new QQmlCompilePass(typeCompiler);
}

//  QString QQmlCompilePass::stringAt(int idx) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QQmlCompilePass8stringAtEi(
    const QQmlCompilePass *self,
    int idx) {
  return new QString(self->stringAt(idx));
}

//  void QQmlCompilePass::recordError(const QV4::CompiledData::Location
//      &location, const QString &description) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15QQmlCompilePass11recordErrorERKN3QV412CompiledData8LocationERK7QString(
    const QQmlCompilePass *self,
    const QV4::CompiledData::Location *location,
    const QString *description) {
  self->recordError(*location, *description);
}

//  QV4::ResolvedTypeReference *QQmlCompilePass::resolvedType(int id) const
extern "C" Q_DECL_EXPORT
QV4::ResolvedTypeReference *ritual_ZNK15QQmlCompilePass12resolvedTypeEi(
    const QQmlCompilePass *self,
    int id) {
  return self->resolvedType(id);
}

//  QQmlCompilePass::~QQmlCompilePass()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlCompilePassD1Ev(QQmlCompilePass *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlCompilePass::QQmlCompilePass(const QQmlCompilePass &other)
extern "C" Q_DECL_EXPORT
QQmlCompilePass *ritual_ZN15QQmlCompilePassC1ERKS_(
    const QQmlCompilePass *other) {
  return new QQmlCompilePass(*other);
}

//  reads the data member QQmlTypeCompiler * QQmlCompilePass::compiler
extern "C" Q_DECL_EXPORT
QQmlTypeCompiler *ritual_get_15QQmlCompilePass8compiler(
    QQmlCompilePass *self) {
  return self->compiler;
}

//  writes the data member QQmlTypeCompiler * QQmlCompilePass::compiler
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlCompilePass8compiler(
    QQmlCompilePass *self,
    QQmlTypeCompiler *value) {
  self->compiler = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlCompilePass, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlCompilePass() {
  return new QMetaType(QMetaType::fromType<QQmlCompilePass>());
}
