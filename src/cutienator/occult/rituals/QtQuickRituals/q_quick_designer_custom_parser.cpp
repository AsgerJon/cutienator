//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickdesignercustomparserobject_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_designer)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickdesignercustomparserobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickdesignercustomparserobject_p.h>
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

//  from ../qtdeclarative/src/quick/designer/qquickdesignercustomparserobject.cpp, line 11, as _ZN26QQuickDesignerCustomParser14verifyBindingsERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEERK5QListIPKNS2_7BindingEE
inline void QQuickDesignerCustomParser::verifyBindings(
        const QQmlRefPointer<QV4::CompiledData::CompilationUnit> &,
        const QList<const QV4::CompiledData::Binding *> &)
{
    /* Nothing to do we accept anything */
}

//  from ../qtdeclarative/src/quick/designer/qquickdesignercustomparserobject.cpp, line 18, as _ZN26QQuickDesignerCustomParser13applyBindingsEP7QObjectRK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEERK5QListIPKNS3_12CompiledData7BindingEE
inline void QQuickDesignerCustomParser::applyBindings(
        QObject *, const QQmlRefPointer<QV4::ExecutableCompilationUnit> &,
        const QList<const QV4::CompiledData::Binding *> &)
{
    /* Nothing to do we accept anything */
}
//  -----------------------------------------------------------------------

//  A QQuickDesignerCustomParser that Python can take functions over in. Every QQuickDesignerCustomParser
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickDesignerCustomParserCall0)(const void *, const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *, const QList<const QV4::CompiledData::Binding *> *, int *);
typedef void (*CuteQQuickDesignerCustomParserCall1)(const void *, QObject *, const QQmlRefPointer<QV4::ExecutableCompilationUnit> *, const QList<const QV4::CompiledData::Binding *> *, int *);
class CuteQQuickDesignerCustomParser : public QQuickDesignerCustomParser {
public:
  using QQuickDesignerCustomParser::QQuickDesignerCustomParser;
  CuteQQuickDesignerCustomParser(const QQuickDesignerCustomParser & other) : QQuickDesignerCustomParser(other) {}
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

  //  void QQuickDesignerCustomParser::verifyBindings(const
  //      QQmlRefPointer<QV4::CompiledData::CompilationUnit>
  //      &compilationUnit, const QList<const QV4::CompiledData::Binding *>
  //      &props)
  void verifyBindings(
      const QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
      const QList<const QV4::CompiledData::Binding *> &props) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickDesignerCustomParserCall0 cuteCall = reinterpret_cast<CuteQQuickDesignerCustomParserCall0>(taken[0]);
      cuteCall(this, &compilationUnit, &props, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickDesignerCustomParser::verifyBindings(compilationUnit, props);
  }

  //  void QQuickDesignerCustomParser::applyBindings(QObject *obj, const
  //      QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
  //      const QList<const QV4::CompiledData::Binding *> &bindings)
  void applyBindings(
      QObject *obj,
      const QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
      const QList<const QV4::CompiledData::Binding *> &bindings) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickDesignerCustomParserCall1 cuteCall = reinterpret_cast<CuteQQuickDesignerCustomParserCall1>(taken[1]);
      cuteCall(this, obj, &compilationUnit, &bindings, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickDesignerCustomParser::applyBindings(obj, compilationUnit, bindings);
  }
};

//  QQuickDesignerCustomParser::QQuickDesignerCustomParser()
extern "C" Q_DECL_EXPORT
QQuickDesignerCustomParser *ritual_ZN26QQuickDesignerCustomParserC1Ev() {
  return new CuteQQuickDesignerCustomParser();
}

//  void QQuickDesignerCustomParser::verifyBindings(const
//      QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
//      const QList<const QV4::CompiledData::Binding *> &props)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickDesignerCustomParser14verifyBindingsERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEERK5QListIPKNS2_7BindingEE(
    QQuickDesignerCustomParser *self,
    const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *compilationUnit,
    const QList<const QV4::CompiledData::Binding *> *props) {
  self->verifyBindings(*compilationUnit, *props);
}

//  void QQuickDesignerCustomParser::applyBindings(QObject *obj, const
//      QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
//      const QList<const QV4::CompiledData::Binding *> &bindings)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickDesignerCustomParser13applyBindingsEP7QObjectRK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEERK5QListIPKNS3_12CompiledData7BindingEE(
    QQuickDesignerCustomParser *self,
    QObject *obj,
    const QQmlRefPointer<QV4::ExecutableCompilationUnit> *compilationUnit,
    const QList<const QV4::CompiledData::Binding *> *bindings) {
  self->applyBindings(obj, *compilationUnit, *bindings);
}

//  QQuickDesignerCustomParser::~QQuickDesignerCustomParser()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickDesignerCustomParserD1Ev(
    QQuickDesignerCustomParser *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_designer)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_designer)

//  QQuickDesignerCustomParser::QQuickDesignerCustomParser(const
//      QQuickDesignerCustomParser &other)
extern "C" Q_DECL_EXPORT
QQuickDesignerCustomParser *ritual_ZN26QQuickDesignerCustomParserC1ERKS_(
    const QQuickDesignerCustomParser *other) {
  return new CuteQQuickDesignerCustomParser(*other);
}

#endif  // QT_CONFIG(quick_designer)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_designer)

//  void QQuickDesignerCustomParser::verifyBindings(const
//      QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
//      const QList<const QV4::CompiledData::Binding *> &props)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickDesignerCustomParser14verifyBindingsERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEERK5QListIPKNS2_7BindingEE(
    QQuickDesignerCustomParser *self,
    const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *compilationUnit,
    const QList<const QV4::CompiledData::Binding *> *props) {
  self->QQuickDesignerCustomParser::verifyBindings(*compilationUnit, *props);
}

//  void QQuickDesignerCustomParser::applyBindings(QObject *obj, const
//      QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
//      const QList<const QV4::CompiledData::Binding *> &bindings)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickDesignerCustomParser13applyBindingsEP7QObjectRK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEERK5QListIPKNS3_12CompiledData7BindingEE(
    QQuickDesignerCustomParser *self,
    QObject *obj,
    const QQmlRefPointer<QV4::ExecutableCompilationUnit> *compilationUnit,
    const QList<const QV4::CompiledData::Binding *> *bindings) {
  self->QQuickDesignerCustomParser::applyBindings(
      obj,
      *compilationUnit,
      *bindings);
}

//  a Python function taken by a CuteQQuickDesignerCustomParser, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickDesignerCustomParser(
    QQuickDesignerCustomParser *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickDesignerCustomParser *>(self)->take(key, call);
}

//  the QMetaType of QQuickDesignerCustomParser, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickDesignerCustomParser() {
  return new QMetaType(QMetaType::fromType<QQuickDesignerCustomParser>());
}

#endif  // QT_CONFIG(quick_designer)
