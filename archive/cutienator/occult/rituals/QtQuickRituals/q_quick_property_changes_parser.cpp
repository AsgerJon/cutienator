//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpropertychanges_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickpropertychanges_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickpropertychanges_p.h>
#include <QtQml/private/qqmlopenmetaobject_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtQml/qqmlinfo.h>
#include <QtQml/private/qqmlcustomparser_p.h>
#include <QtQml/qqmlexpression.h>
#include <QtQml/private/qqmlbinding_p.h>
#include <QtQml/qqmlcontext.h>
#include <QtQml/private/qqmlproperty_p.h>
#include <QtQml/private/qqmlcontext_p.h>
#include <QtQuick/private/qquickstate_p_p.h>
#include <QtQml/private/qqmlboundsignal_p.h>
#include <QtQml/private/qv4qmlcontext_p.h>
#include <QtQml/private/qqmlpropertybinding_p.h>
#include <QtQml/private/qqmlirbuilder_p.h>
#include <QtCore/qdebug.h>
#include <QtQml/private/qqmlsignalnames_p.h>
#include <QtCore/private/qobject_p.h>
#include <QtCore/qpointer.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/util/qquickpropertychanges.cpp, line 339, as _ZN27QQuickPropertyChangesParser14verifyBindingsERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEERK5QListIPKNS2_7BindingEE
inline void QQuickPropertyChangesParser::verifyBindings(
        const QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
        const QList<const QV4::CompiledData::Binding *> &props)
{
    for (int ii = 0; ii < props.size(); ++ii)
        verifyList(compilationUnit, props.at(ii));
}

//  from ../qtdeclarative/src/quick/util/qquickpropertychanges.cpp, line 218, as _ZN27QQuickPropertyChangesParser10verifyListERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEEPKNS2_7BindingE
inline void QQuickPropertyChangesParser::verifyList(
        const QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
        const QV4::CompiledData::Binding *binding)
{
    switch (binding->type()) {
    case QV4::CompiledData::Binding::Type_Object:
        error(compilationUnit->objectAt(binding->value.objectIndex),
              QQuickPropertyChanges::tr(
                      "PropertyChanges does not support creating state-specific objects."));
        break;
    case QV4::CompiledData::Binding::Type_GroupProperty:
    case QV4::CompiledData::Binding::Type_AttachedProperty: {
        const QV4::CompiledData::Object *subObj = compilationUnit->objectAt(binding->value.objectIndex);
        const QV4::CompiledData::Binding *subBinding = subObj->bindingTable();
        for (quint32 i = 0; i < subObj->nBindings; ++i, ++subBinding)
            verifyList(compilationUnit, subBinding);
        break;
    }
    default:
        break;
    }
}
//  -----------------------------------------------------------------------

//  A QQuickPropertyChangesParser that Python can take functions over in. Every QQuickPropertyChangesParser
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickPropertyChangesParserCall0)(const void *, const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *, const QList<const QV4::CompiledData::Binding *> *, int *);
typedef void (*CuteQQuickPropertyChangesParserCall1)(const void *, QObject *, const QQmlRefPointer<QV4::ExecutableCompilationUnit> *, const QList<const QV4::CompiledData::Binding *> *, int *);
class CuteQQuickPropertyChangesParser : public QQuickPropertyChangesParser {
public:
  using QQuickPropertyChangesParser::QQuickPropertyChangesParser;
  CuteQQuickPropertyChangesParser(const QQuickPropertyChangesParser & other) : QQuickPropertyChangesParser(other) {}
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlCustomParser14verifyBindingsERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEERK5QListIPKNS2_7BindingEE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlCustomParser13applyBindingsEP7QObjectRK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEERK5QListIPKNS3_12CompiledData7BindingEE")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  void QQuickPropertyChangesParser::verifyBindings(const
  //      QQmlRefPointer<QV4::CompiledData::CompilationUnit>
  //      &compilationUnit, const QList<const QV4::CompiledData::Binding *>
  //      &props)
  void verifyBindings(
      const QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
      const QList<const QV4::CompiledData::Binding *> &props) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickPropertyChangesParserCall0 cuteCall = reinterpret_cast<CuteQQuickPropertyChangesParserCall0>(taken[0]);
      cuteCall(this, &compilationUnit, &props, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickPropertyChangesParser::verifyBindings(compilationUnit, props);
  }

  //  void QQuickPropertyChangesParser::applyBindings(QObject *obj, const
  //      QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
  //      const QList<const QV4::CompiledData::Binding *> &bindings)
  void applyBindings(
      QObject *obj,
      const QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
      const QList<const QV4::CompiledData::Binding *> &bindings) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickPropertyChangesParserCall1 cuteCall = reinterpret_cast<CuteQQuickPropertyChangesParserCall1>(taken[1]);
      cuteCall(this, obj, &compilationUnit, &bindings, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickPropertyChangesParser::applyBindings(obj, compilationUnit, bindings);
  }
};

//  void QQuickPropertyChangesParser::verifyList(const
//      QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
//      const QV4::CompiledData::Binding *binding)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickPropertyChangesParser10verifyListERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEEPKNS2_7BindingE(
    QQuickPropertyChangesParser *self,
    const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *compilationUnit,
    const QV4::CompiledData::Binding *binding) {
  self->verifyList(*compilationUnit, binding);
}

//  void QQuickPropertyChangesParser::verifyBindings(const
//      QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
//      const QList<const QV4::CompiledData::Binding *> &props)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickPropertyChangesParser14verifyBindingsERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEERK5QListIPKNS2_7BindingEE(
    QQuickPropertyChangesParser *self,
    const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *compilationUnit,
    const QList<const QV4::CompiledData::Binding *> *props) {
  self->verifyBindings(*compilationUnit, *props);
}

//  void QQuickPropertyChangesParser::applyBindings(QObject *obj, const
//      QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
//      const QList<const QV4::CompiledData::Binding *> &bindings)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickPropertyChangesParser13applyBindingsEP7QObjectRK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEERK5QListIPKNS3_12CompiledData7BindingEE(
    QQuickPropertyChangesParser *self,
    QObject *obj,
    const QQmlRefPointer<QV4::ExecutableCompilationUnit> *compilationUnit,
    const QList<const QV4::CompiledData::Binding *> *bindings) {
  self->applyBindings(obj, *compilationUnit, *bindings);
}

//  QQuickPropertyChangesParser::~QQuickPropertyChangesParser()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickPropertyChangesParserD1Ev(
    QQuickPropertyChangesParser *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QQuickPropertyChangesParser::verifyBindings(const
//      QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
//      const QList<const QV4::CompiledData::Binding *> &props)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QQuickPropertyChangesParser14verifyBindingsERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEERK5QListIPKNS2_7BindingEE(
    QQuickPropertyChangesParser *self,
    const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *compilationUnit,
    const QList<const QV4::CompiledData::Binding *> *props) {
  self->QQuickPropertyChangesParser::verifyBindings(
      *compilationUnit,
      *props);
}

//  a Python function taken by a CuteQQuickPropertyChangesParser, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickPropertyChangesParser(
    QQuickPropertyChangesParser *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickPropertyChangesParser *>(self)->take(key, call);
}
