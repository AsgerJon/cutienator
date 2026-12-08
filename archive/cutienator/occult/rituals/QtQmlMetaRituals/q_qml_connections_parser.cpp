//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlMeta/6.12.0/QtQmlMeta/private/qqmlconnections_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlMeta/QtQmlMeta>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlMeta/private/qqmlconnections_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlMeta/private/qqmlconnections_p.h>
#include <QtQml/private/qqmlboundsignal_p.h>
#include <QtQml/private/qqmlcontext_p.h>
#include <QtQml/private/qqmlexpression_p.h>
#include <QtQml/private/qqmlproperty_p.h>
#include <QtQml/private/qqmlsignalnames_p.h>
#include <QtQml/private/qqmlvmemetaobject_p.h>
#include <QtQml/private/qv4jscall_p.h>
#include <QtQml/private/qv4qobjectwrapper_p.h>
#include <QtQml/qqmlcontext.h>
#include <QtQml/qqmlinfo.h>
#include <QtCore/qdebug.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qstringlist.h>
#include <QtCore/private/qobject_p.h>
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

//  from ../qtdeclarative/src/qmlmeta/types/qqmlconnections.cpp, line 334, as _ZN21QQmlConnectionsParser14verifyBindingsERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEERK5QListIPKNS2_7BindingEE
inline void QQmlConnectionsParser::verifyBindings(
        const QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
        const QList<const QV4::CompiledData::Binding *> &props)
{
    for (int ii = 0; ii < props.size(); ++ii) {
        const QV4::CompiledData::Binding *binding = props.at(ii);
        const QString &propName = compilationUnit->stringAt(binding->propertyNameIndex);

        if (!QQmlSignalNames::isHandlerName(propName)) {
            error(props.at(ii), QQmlConnections::tr("Cannot assign to non-existent property \"%1\"").arg(propName));
            return;
        }

        if (binding->type() == QV4::CompiledData::Binding::Type_Script)
            continue;

        if (binding->type() >= QV4::CompiledData::Binding::Type_Object) {
            const QV4::CompiledData::Object *target = compilationUnit->objectAt(binding->value.objectIndex);
            if (!compilationUnit->stringAt(target->inheritedTypeNameIndex).isEmpty())
                error(binding, QQmlConnections::tr("Connections: nested objects not allowed"));
            else
                error(binding, QQmlConnections::tr("Connections: syntax error"));
            return;
        }

        error(binding, QQmlConnections::tr("Connections: script expected"));
        return;
    }
}
//  -----------------------------------------------------------------------

//  A QQmlConnectionsParser that Python can take functions over in. Every QQmlConnectionsParser
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlConnectionsParserCall0)(const void *, const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *, const QList<const QV4::CompiledData::Binding *> *, int *);
typedef void (*CuteQQmlConnectionsParserCall1)(const void *, QObject *, const QQmlRefPointer<QV4::ExecutableCompilationUnit> *, const QList<const QV4::CompiledData::Binding *> *, int *);
class CuteQQmlConnectionsParser : public QQmlConnectionsParser {
public:
  using QQmlConnectionsParser::QQmlConnectionsParser;
  CuteQQmlConnectionsParser(const QQmlConnectionsParser & other) : QQmlConnectionsParser(other) {}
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

  //  void QQmlConnectionsParser::verifyBindings(const
  //      QQmlRefPointer<QV4::CompiledData::CompilationUnit>
  //      &compilationUnit, const QList<const QV4::CompiledData::Binding *>
  //      &props)
  void verifyBindings(
      const QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
      const QList<const QV4::CompiledData::Binding *> &props) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlConnectionsParserCall0 cuteCall = reinterpret_cast<CuteQQmlConnectionsParserCall0>(taken[0]);
      cuteCall(this, &compilationUnit, &props, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlConnectionsParser::verifyBindings(compilationUnit, props);
  }

  //  void QQmlConnectionsParser::applyBindings(QObject *object, const
  //      QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
  //      const QList<const QV4::CompiledData::Binding *> &bindings)
  void applyBindings(
      QObject *object,
      const QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
      const QList<const QV4::CompiledData::Binding *> &bindings) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQmlConnectionsParserCall1 cuteCall = reinterpret_cast<CuteQQmlConnectionsParserCall1>(taken[1]);
      cuteCall(this, object, &compilationUnit, &bindings, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlConnectionsParser::applyBindings(object, compilationUnit, bindings);
  }
};

//  void QQmlConnectionsParser::verifyBindings(const
//      QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
//      const QList<const QV4::CompiledData::Binding *> &props)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlConnectionsParser14verifyBindingsERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEERK5QListIPKNS2_7BindingEE(
    QQmlConnectionsParser *self,
    const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *compilationUnit,
    const QList<const QV4::CompiledData::Binding *> *props) {
  self->verifyBindings(*compilationUnit, *props);
}

//  void QQmlConnectionsParser::applyBindings(QObject *object, const
//      QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
//      const QList<const QV4::CompiledData::Binding *> &bindings)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlConnectionsParser13applyBindingsEP7QObjectRK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEERK5QListIPKNS3_12CompiledData7BindingEE(
    QQmlConnectionsParser *self,
    QObject *object,
    const QQmlRefPointer<QV4::ExecutableCompilationUnit> *compilationUnit,
    const QList<const QV4::CompiledData::Binding *> *bindings) {
  self->applyBindings(object, *compilationUnit, *bindings);
}

//  QQmlConnectionsParser::~QQmlConnectionsParser()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlConnectionsParserD1Ev(QQmlConnectionsParser *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QQmlConnectionsParser::verifyBindings(const
//      QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
//      const QList<const QV4::CompiledData::Binding *> &props)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QQmlConnectionsParser14verifyBindingsERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEERK5QListIPKNS2_7BindingEE(
    QQmlConnectionsParser *self,
    const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *compilationUnit,
    const QList<const QV4::CompiledData::Binding *> *props) {
  self->QQmlConnectionsParser::verifyBindings(*compilationUnit, *props);
}

//  a Python function taken by a CuteQQmlConnectionsParser, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlConnectionsParser(
    QQmlConnectionsParser *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlConnectionsParser *>(self)->take(key, call);
}
