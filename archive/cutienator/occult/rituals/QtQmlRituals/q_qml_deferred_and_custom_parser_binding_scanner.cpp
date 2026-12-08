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

//  from ../qtdeclarative/src/qml/qml/qqmltypecompiler.cpp, line 17, as local:qqmltypecompiler.cpp:COMPILE_EXCEPTION
#define COMPILE_EXCEPTION(token, desc) \

//  from ../qtdeclarative/src/qml/qml/qqmltypecompiler.cpp, line 280, as _ZN15QQmlCompilePassC2EP16QQmlTypeCompiler
inline QQmlCompilePass::QQmlCompilePass(QQmlTypeCompiler *typeCompiler)
    : compiler(typeCompiler)
{
}

//  from ../qtdeclarative/src/qml/qml/qqmltypecompiler.cpp, line 224, as _ZN16QQmlTypeCompiler14propertyCachesEv
inline QQmlPropertyCacheVector *QQmlTypeCompiler::propertyCaches()
{
    return &m_propertyCaches;
}

//  from ../qtdeclarative/src/qml/qml/qqmltypecompiler.cpp, line 219, as _ZNK16QQmlTypeCompiler10qmlObjectsEv
inline QList<QmlIR::Object *> *QQmlTypeCompiler::qmlObjects() const
{
    return &document->objects;
}

//  from ../qtdeclarative/src/qml/qml/qqmltypecompiler.cpp, line 1028, as _ZN41QQmlDeferredAndCustomParserBindingScannerC1EP16QQmlTypeCompiler
inline QQmlDeferredAndCustomParserBindingScanner::QQmlDeferredAndCustomParserBindingScanner(QQmlTypeCompiler *typeCompiler)
    : QQmlCompilePass(typeCompiler)
    , qmlObjects(typeCompiler->qmlObjects())
    , propertyCaches(typeCompiler->propertyCaches())
    , customParsers(typeCompiler->customParserCache())
    , _seenObjectWithId(false)
{
}
//  -----------------------------------------------------------------------

//  QString QQmlDeferredAndCustomParserBindingScanner::tr(const char
//      *sourceText, const char *disambiguation, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN41QQmlDeferredAndCustomParserBindingScanner2trEPKcS1_i(
    const char *sourceText,
    const char *disambiguation,
    int n) {
  return new QString(
      QQmlDeferredAndCustomParserBindingScanner::tr(
          sourceText,
          disambiguation,
          n));
}

//  QQmlDeferredAndCustomParserBindingScanner::QQmlDeferredAndCustomParserBin
//      dingScanner(QQmlTypeCompiler *typeCompiler)
extern "C" Q_DECL_EXPORT
QQmlDeferredAndCustomParserBindingScanner *ritual_ZN41QQmlDeferredAndCustomParserBindingScannerC1EP16QQmlTypeCompiler(
    QQmlTypeCompiler *typeCompiler) {
  return new QQmlDeferredAndCustomParserBindingScanner(typeCompiler);
}

//  QQmlDeferredAndCustomParserBindingScanner::~QQmlDeferredAndCustomParserBi
//      ndingScanner()
extern "C" Q_DECL_EXPORT
void ritual_ZN41QQmlDeferredAndCustomParserBindingScannerD1Ev(
    QQmlDeferredAndCustomParserBindingScanner *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qqmlcustomparser_p.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QQmlDeferredAndCustomParserBindingScanner::QQmlDeferredAndCustomParserBin
//      dingScanner(const QQmlDeferredAndCustomParserBindingScanner &other)
extern "C" Q_DECL_EXPORT
QQmlDeferredAndCustomParserBindingScanner *ritual_ZN41QQmlDeferredAndCustomParserBindingScannerC1ERKS_(
    const QQmlDeferredAndCustomParserBindingScanner *other) {
  return new QQmlDeferredAndCustomParserBindingScanner(*other);
}

//  reads the data member QList<QmlIR::Object *> *
//      QQmlDeferredAndCustomParserBindingScanner::qmlObjects
extern "C" Q_DECL_EXPORT
QList<QmlIR::Object *> *ritual_get_41QQmlDeferredAndCustomParserBindingScanner10qmlObjects(
    QQmlDeferredAndCustomParserBindingScanner *self) {
  return self->qmlObjects;
}

//  writes the data member QList<QmlIR::Object *> *
//      QQmlDeferredAndCustomParserBindingScanner::qmlObjects
extern "C" Q_DECL_EXPORT
void ritual_set_41QQmlDeferredAndCustomParserBindingScanner10qmlObjects(
    QQmlDeferredAndCustomParserBindingScanner *self,
    QList<QmlIR::Object *> *value) {
  self->qmlObjects = value;
}

//  reads the data member const QQmlPropertyCacheVector *const
//      QQmlDeferredAndCustomParserBindingScanner::propertyCaches
extern "C" Q_DECL_EXPORT
const QQmlPropertyCacheVector *ritual_get_41QQmlDeferredAndCustomParserBindingScanner14propertyCaches(
    QQmlDeferredAndCustomParserBindingScanner *self) {
  return self->propertyCaches;
}

//  reads the data member const QHash<int, QQmlCustomParser *> &
//      QQmlDeferredAndCustomParserBindingScanner::customParsers
extern "C" Q_DECL_EXPORT
QHash<int, QQmlCustomParser *> *ritual_get_41QQmlDeferredAndCustomParserBindingScanner13customParsers(
    QQmlDeferredAndCustomParserBindingScanner *self) {
  return new QHash<int, QQmlCustomParser *>(self->customParsers);
}

//  reads the data member bool
//      QQmlDeferredAndCustomParserBindingScanner::_seenObjectWithId
extern "C" Q_DECL_EXPORT
bool ritual_get_41QQmlDeferredAndCustomParserBindingScanner17_seenObjectWithId(
    QQmlDeferredAndCustomParserBindingScanner *self) {
  return self->_seenObjectWithId;
}

//  writes the data member bool
//      QQmlDeferredAndCustomParserBindingScanner::_seenObjectWithId
extern "C" Q_DECL_EXPORT
void ritual_set_41QQmlDeferredAndCustomParserBindingScanner17_seenObjectWithId(
    QQmlDeferredAndCustomParserBindingScanner *self,
    bool value) {
  self->_seenObjectWithId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlDeferredAndCustomParserBindingScanner, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDeferredAndCustomParserBindingScanner() {
  return new QMetaType(QMetaType::fromType<QQmlDeferredAndCustomParserBindingScanner>());
}
