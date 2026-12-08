//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlirbuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <cstring>

//  A QmlIR::ScriptDirectivesCollector that Python can take functions over in. Every QmlIR::ScriptDirectivesCollector
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQmlIR_ScriptDirectivesCollectorCall0)(const void *, int *);
typedef void (*CuteQmlIR_ScriptDirectivesCollectorCall1)(const void *, const QString *, const QString *, int, int, int *);
typedef void (*CuteQmlIR_ScriptDirectivesCollectorCall2)(const void *, const QString *, const QString *, const QString *, int, int, int *);
class CuteQmlIR_ScriptDirectivesCollector : public QmlIR::ScriptDirectivesCollector {
public:
  using QmlIR::ScriptDirectivesCollector::ScriptDirectivesCollector;
  CuteQmlIR_ScriptDirectivesCollector(const QmlIR::ScriptDirectivesCollector & other) : QmlIR::ScriptDirectivesCollector(other) {}
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN6QQmlJS10Directives13pragmaLibraryEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS10Directives10importFileERK7QStringS3_ii")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QQmlJS10Directives12importModuleERK7QStringS3_S3_ii")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  void QmlIR::ScriptDirectivesCollector::pragmaLibrary()
  void pragmaLibrary() override {
    if (taken[0]) {
      int handled = 0;
      CuteQmlIR_ScriptDirectivesCollectorCall0 call = reinterpret_cast<CuteQmlIR_ScriptDirectivesCollectorCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QmlIR::ScriptDirectivesCollector::pragmaLibrary();
  }

  //  void QmlIR::ScriptDirectivesCollector::importFile(const QString
  //      &jsfile, const QString &module, int lineNumber, int column)
  void importFile(
      const QString &jsfile,
      const QString &module,
      int lineNumber,
      int column) override {
    if (taken[1]) {
      int handled = 0;
      CuteQmlIR_ScriptDirectivesCollectorCall1 call = reinterpret_cast<CuteQmlIR_ScriptDirectivesCollectorCall1>(taken[1]);
      call(this, &jsfile, &module, lineNumber, column, &handled);
      if (handled) return;
    }
    QmlIR::ScriptDirectivesCollector::importFile(jsfile, module, lineNumber, column);
  }

  //  void QmlIR::ScriptDirectivesCollector::importModule(const QString
  //      &uri, const QString &version, const QString &module, int
  //      lineNumber, int column)
  void importModule(
      const QString &uri,
      const QString &version,
      const QString &module,
      int lineNumber,
      int column) override {
    if (taken[2]) {
      int handled = 0;
      CuteQmlIR_ScriptDirectivesCollectorCall2 call = reinterpret_cast<CuteQmlIR_ScriptDirectivesCollectorCall2>(taken[2]);
      call(this, &uri, &version, &module, lineNumber, column, &handled);
      if (handled) return;
    }
    QmlIR::ScriptDirectivesCollector::importModule(uri, version, module, lineNumber, column);
  }
};

//  QmlIR::ScriptDirectivesCollector::ScriptDirectivesCollector(QmlIR::Docume
//      nt *doc)
extern "C" Q_DECL_EXPORT
QmlIR::ScriptDirectivesCollector *ritual_ZN5QmlIR25ScriptDirectivesCollectorC1EPNS_8DocumentE(
    QmlIR::Document *doc) {
  return new CuteQmlIR_ScriptDirectivesCollector(doc);
}

//  void QmlIR::ScriptDirectivesCollector::pragmaLibrary()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QmlIR25ScriptDirectivesCollector13pragmaLibraryEv(
    QmlIR::ScriptDirectivesCollector *self) {
  self->pragmaLibrary();
}

//  void QmlIR::ScriptDirectivesCollector::importFile(const QString &jsfile,
//      const QString &module, int lineNumber, int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QmlIR25ScriptDirectivesCollector10importFileERK7QStringS3_ii(
    QmlIR::ScriptDirectivesCollector *self,
    const QString *jsfile,
    const QString *module,
    int lineNumber,
    int column) {
  self->importFile(*jsfile, *module, lineNumber, column);
}

//  void QmlIR::ScriptDirectivesCollector::importModule(const QString &uri,
//      const QString &version, const QString &module, int lineNumber, int
//      column)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QmlIR25ScriptDirectivesCollector12importModuleERK7QStringS3_S3_ii(
    QmlIR::ScriptDirectivesCollector *self,
    const QString *uri,
    const QString *version,
    const QString *module,
    int lineNumber,
    int column) {
  self->importModule(*uri, *version, *module, lineNumber, column);
}

//  QmlIR::ScriptDirectivesCollector::~ScriptDirectivesCollector()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QmlIR25ScriptDirectivesCollectorD1Ev(
    QmlIR::ScriptDirectivesCollector *self) {
  delete self;
}

//  a Python function taken by a CuteQmlIR_ScriptDirectivesCollector, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QmlIR_ScriptDirectivesCollector(
    QmlIR::ScriptDirectivesCollector *self,
    const char *key,
    void *call) {
  return static_cast<CuteQmlIR_ScriptDirectivesCollector *>(self)->take(key, call);
}

//  void QmlIR::ScriptDirectivesCollector::pragmaLibrary()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QmlIR25ScriptDirectivesCollector13pragmaLibraryEv(
    QmlIR::ScriptDirectivesCollector *self) {
  self->QmlIR::ScriptDirectivesCollector::pragmaLibrary();
}

//  void QmlIR::ScriptDirectivesCollector::importFile(const QString &jsfile,
//      const QString &module, int lineNumber, int column)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QmlIR25ScriptDirectivesCollector10importFileERK7QStringS3_ii(
    QmlIR::ScriptDirectivesCollector *self,
    const QString *jsfile,
    const QString *module,
    int lineNumber,
    int column) {
  self->QmlIR::ScriptDirectivesCollector::importFile(
      *jsfile,
      *module,
      lineNumber,
      column);
}

//  void QmlIR::ScriptDirectivesCollector::importModule(const QString &uri,
//      const QString &version, const QString &module, int lineNumber, int
//      column)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QmlIR25ScriptDirectivesCollector12importModuleERK7QStringS3_S3_ii(
    QmlIR::ScriptDirectivesCollector *self,
    const QString *uri,
    const QString *version,
    const QString *module,
    int lineNumber,
    int column) {
  self->QmlIR::ScriptDirectivesCollector::importModule(
      *uri,
      *version,
      *module,
      lineNumber,
      column);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QmlIR::ScriptDirectivesCollector::ScriptDirectivesCollector(const
//      QmlIR::ScriptDirectivesCollector &other)
extern "C" Q_DECL_EXPORT
QmlIR::ScriptDirectivesCollector *ritual_ZN5QmlIR25ScriptDirectivesCollectorC1ERKS0_(
    const QmlIR::ScriptDirectivesCollector *other) {
  return new CuteQmlIR_ScriptDirectivesCollector(*other);
}

//  reads the data member QmlIR::Document *
//      QmlIR::ScriptDirectivesCollector::document
extern "C" Q_DECL_EXPORT
QmlIR::Document *ritual_get_5QmlIR25ScriptDirectivesCollector8document(
    QmlIR::ScriptDirectivesCollector *self) {
  return self->document;
}

//  writes the data member QmlIR::Document *
//      QmlIR::ScriptDirectivesCollector::document
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR25ScriptDirectivesCollector8document(
    QmlIR::ScriptDirectivesCollector *self,
    QmlIR::Document *value) {
  self->document = value;
}

//  reads the data member QQmlJS::Engine *
//      QmlIR::ScriptDirectivesCollector::engine
extern "C" Q_DECL_EXPORT
QQmlJS::Engine *ritual_get_5QmlIR25ScriptDirectivesCollector6engine(
    QmlIR::ScriptDirectivesCollector *self) {
  return self->engine;
}

//  writes the data member QQmlJS::Engine *
//      QmlIR::ScriptDirectivesCollector::engine
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR25ScriptDirectivesCollector6engine(
    QmlIR::ScriptDirectivesCollector *self,
    QQmlJS::Engine *value) {
  self->engine = value;
}

//  reads the data member QV4::Compiler::JSUnitGenerator *
//      QmlIR::ScriptDirectivesCollector::jsGenerator
extern "C" Q_DECL_EXPORT
QV4::Compiler::JSUnitGenerator *ritual_get_5QmlIR25ScriptDirectivesCollector11jsGenerator(
    QmlIR::ScriptDirectivesCollector *self) {
  return self->jsGenerator;
}

//  writes the data member QV4::Compiler::JSUnitGenerator *
//      QmlIR::ScriptDirectivesCollector::jsGenerator
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR25ScriptDirectivesCollector11jsGenerator(
    QmlIR::ScriptDirectivesCollector *self,
    QV4::Compiler::JSUnitGenerator *value) {
  self->jsGenerator = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QmlIR::ScriptDirectivesCollector, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QmlIR_ScriptDirectivesCollector() {
  return new QMetaType(QMetaType::fromType<QmlIR::ScriptDirectivesCollector>());
}
