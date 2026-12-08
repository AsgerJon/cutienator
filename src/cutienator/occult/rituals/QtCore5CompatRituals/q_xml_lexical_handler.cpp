//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/qxml.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore5Compat/qxml.h>
#include <QtCore/qstring.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QXmlLexicalHandler that Python can take functions over in. Every QXmlLexicalHandler
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQXmlLexicalHandlerCall0)(const void *, const QString *, const QString *, const QString *, int *);
typedef bool (*CuteQXmlLexicalHandlerCall1)(const void *, int *);
typedef bool (*CuteQXmlLexicalHandlerCall2)(const void *, const QString *, int *);
typedef bool (*CuteQXmlLexicalHandlerCall3)(const void *, const QString *, int *);
typedef bool (*CuteQXmlLexicalHandlerCall4)(const void *, int *);
typedef bool (*CuteQXmlLexicalHandlerCall5)(const void *, int *);
typedef bool (*CuteQXmlLexicalHandlerCall6)(const void *, const QString *, int *);
typedef QString * (*CuteQXmlLexicalHandlerCall7)(const void *, int *);
class CuteQXmlLexicalHandler : public QXmlLexicalHandler {
public:
  using QXmlLexicalHandler::QXmlLexicalHandler;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN18QXmlLexicalHandler8startDTDERK7QStringS2_S2_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QXmlLexicalHandler6endDTDEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QXmlLexicalHandler11startEntityERK7QString")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QXmlLexicalHandler9endEntityERK7QString")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QXmlLexicalHandler10startCDATAEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QXmlLexicalHandler8endCDATAEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QXmlLexicalHandler7commentERK7QString")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QXmlLexicalHandler11errorStringEv")) {
      taken[7] = call;
      return true;
    }
    return false;
  }

  //  bool QXmlLexicalHandler::startDTD(const QString &name, const QString
  //      &publicId, const QString &systemId)
  bool startDTD(
      const QString &name,
      const QString &publicId,
      const QString &systemId) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQXmlLexicalHandlerCall0 cuteCall = reinterpret_cast<CuteQXmlLexicalHandlerCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &name, &publicId, &systemId, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QXmlLexicalHandler::endDTD()
  bool endDTD() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQXmlLexicalHandlerCall1 cuteCall = reinterpret_cast<CuteQXmlLexicalHandlerCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QXmlLexicalHandler::startEntity(const QString &name)
  bool startEntity(const QString &name) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQXmlLexicalHandlerCall2 cuteCall = reinterpret_cast<CuteQXmlLexicalHandlerCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QXmlLexicalHandler::endEntity(const QString &name)
  bool endEntity(const QString &name) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQXmlLexicalHandlerCall3 cuteCall = reinterpret_cast<CuteQXmlLexicalHandlerCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QXmlLexicalHandler::startCDATA()
  bool startCDATA() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQXmlLexicalHandlerCall4 cuteCall = reinterpret_cast<CuteQXmlLexicalHandlerCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QXmlLexicalHandler::endCDATA()
  bool endCDATA() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQXmlLexicalHandlerCall5 cuteCall = reinterpret_cast<CuteQXmlLexicalHandlerCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QXmlLexicalHandler::comment(const QString &ch)
  bool comment(const QString &ch) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQXmlLexicalHandlerCall6 cuteCall = reinterpret_cast<CuteQXmlLexicalHandlerCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &ch, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QString QXmlLexicalHandler::errorString() const
  QString errorString() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQXmlLexicalHandlerCall7 cuteCall = reinterpret_cast<CuteQXmlLexicalHandlerCall7>(taken[7]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }
};

//  QXmlLexicalHandler::~QXmlLexicalHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QXmlLexicalHandlerD1Ev(QXmlLexicalHandler *self) {
  delete self;
}

//  bool QXmlLexicalHandler::startDTD(const QString &name, const QString
//      &publicId, const QString &systemId)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QXmlLexicalHandler8startDTDERK7QStringS2_S2_(
    QXmlLexicalHandler *self,
    const QString *name,
    const QString *publicId,
    const QString *systemId) {
  return self->startDTD(*name, *publicId, *systemId);
}

//  bool QXmlLexicalHandler::endDTD()
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QXmlLexicalHandler6endDTDEv(QXmlLexicalHandler *self) {
  return self->endDTD();
}

//  bool QXmlLexicalHandler::startEntity(const QString &name)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QXmlLexicalHandler11startEntityERK7QString(
    QXmlLexicalHandler *self,
    const QString *name) {
  return self->startEntity(*name);
}

//  bool QXmlLexicalHandler::endEntity(const QString &name)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QXmlLexicalHandler9endEntityERK7QString(
    QXmlLexicalHandler *self,
    const QString *name) {
  return self->endEntity(*name);
}

//  bool QXmlLexicalHandler::startCDATA()
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QXmlLexicalHandler10startCDATAEv(QXmlLexicalHandler *self) {
  return self->startCDATA();
}

//  bool QXmlLexicalHandler::endCDATA()
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QXmlLexicalHandler8endCDATAEv(QXmlLexicalHandler *self) {
  return self->endCDATA();
}

//  bool QXmlLexicalHandler::comment(const QString &ch)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QXmlLexicalHandler7commentERK7QString(
    QXmlLexicalHandler *self,
    const QString *ch) {
  return self->comment(*ch);
}

//  QString QXmlLexicalHandler::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QXmlLexicalHandler11errorStringEv(
    const QXmlLexicalHandler *self) {
  return new QString(self->errorString());
}

//  QXmlLexicalHandler::QXmlLexicalHandler()
extern "C" Q_DECL_EXPORT
QXmlLexicalHandler *ritual_ZN18QXmlLexicalHandlerC1Ev() {
  return new CuteQXmlLexicalHandler();
}

//  a Python function taken by a CuteQXmlLexicalHandler, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QXmlLexicalHandler(
    QXmlLexicalHandler *self,
    const char *key,
    void *call) {
  return static_cast<CuteQXmlLexicalHandler *>(self)->take(key, call);
}

//  the QMetaType of QXmlLexicalHandler, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlLexicalHandler() {
  return new QMetaType(QMetaType::fromType<QXmlLexicalHandler>());
}
