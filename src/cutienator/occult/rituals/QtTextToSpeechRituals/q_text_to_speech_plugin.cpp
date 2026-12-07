//  Written by dev_tooling.RitualGenerator from the records of
//  QtTextToSpeech/qtexttospeechplugin.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtTextToSpeech/qtexttospeechplugin.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QTextToSpeechPlugin that Python can take functions over in. Every QTextToSpeechPlugin
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQTextToSpeechPluginCall0)(const void *, const QMap<QString, QVariant> *, QObject *, QString *, int *);
class CuteQTextToSpeechPlugin : public QTextToSpeechPlugin {
public:
  using QTextToSpeechPlugin::QTextToSpeechPlugin;
  CuteQTextToSpeechPlugin(const QTextToSpeechPlugin & other) : QTextToSpeechPlugin(other) {}
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK19QTextToSpeechPlugin24createTextToSpeechEngineERK4QMapI7QString8QVariantEP7QObjectPS1_")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  QTextToSpeechEngine
  //      *QTextToSpeechPlugin::createTextToSpeechEngine(const QVariantMap
  //      &parameters, QObject *parent, QString *errorString) const
  QTextToSpeechEngine *createTextToSpeechEngine(
      const QVariantMap &parameters,
      QObject *parent,
      QString *errorString) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTextToSpeechPluginCall0 cuteCall = reinterpret_cast<CuteQTextToSpeechPluginCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &parameters, parent, errorString, &cuteHandled);
      if (cuteHandled) return static_cast<QTextToSpeechEngine *>(cuteGiven);
    }
    return QTextToSpeechPlugin::createTextToSpeechEngine(parameters, parent, errorString);
  }
};

//  QTextToSpeechPlugin::~QTextToSpeechPlugin()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextToSpeechPluginD1Ev(QTextToSpeechPlugin *self) {
  delete self;
}

//  QTextToSpeechEngine *QTextToSpeechPlugin::createTextToSpeechEngine(const
//      QVariantMap &parameters, QObject *parent, QString *errorString) const
extern "C" Q_DECL_EXPORT
QTextToSpeechEngine *ritual_ZNK19QTextToSpeechPlugin24createTextToSpeechEngineERK4QMapI7QString8QVariantEP7QObjectPS1_(
    const QTextToSpeechPlugin *self,
    const QMap<QString, QVariant> *parameters,
    QObject *parent,
    QString *errorString) {
  return self->createTextToSpeechEngine(*parameters, parent, errorString);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextToSpeechPlugin::QTextToSpeechPlugin()
extern "C" Q_DECL_EXPORT
QTextToSpeechPlugin *ritual_ZN19QTextToSpeechPluginC1Ev() {
  return new CuteQTextToSpeechPlugin();
}

//  QTextToSpeechPlugin::QTextToSpeechPlugin(const QTextToSpeechPlugin
//      &other)
extern "C" Q_DECL_EXPORT
QTextToSpeechPlugin *ritual_ZN19QTextToSpeechPluginC1ERKS_(
    const QTextToSpeechPlugin *other) {
  return new CuteQTextToSpeechPlugin(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QTextToSpeechEngine *QTextToSpeechPlugin::createTextToSpeechEngine(const
//      QVariantMap &parameters, QObject *parent, QString *errorString) const
extern "C" Q_DECL_EXPORT
QTextToSpeechEngine *ritual_own_ZNK19QTextToSpeechPlugin24createTextToSpeechEngineERK4QMapI7QString8QVariantEP7QObjectPS1_(
    const QTextToSpeechPlugin *self,
    const QMap<QString, QVariant> *parameters,
    QObject *parent,
    QString *errorString) {
  return self->QTextToSpeechPlugin::createTextToSpeechEngine(
      *parameters,
      parent,
      errorString);
}

//  a Python function taken by a CuteQTextToSpeechPlugin, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTextToSpeechPlugin(
    QTextToSpeechPlugin *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTextToSpeechPlugin *>(self)->take(key, call);
}

//  the QMetaType of QTextToSpeechPlugin, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextToSpeechPlugin() {
  return new QMetaType(QMetaType::fromType<QTextToSpeechPlugin>());
}
