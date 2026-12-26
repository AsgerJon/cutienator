//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/qxml.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-26 (the ledger's P376): 'cuteRead', and with it
//  the four functions 'parse' and 'parseContinue' of the Cute++ class and
//  their rituals ritual_own_ZN16QXmlSimpleReader5parse... and
//  ritual_own_ZN16QXmlSimpleReader13parseContinueEv.
#include <QtCore5Compat/qxml.h>
#include <QtCore/qstring.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  Reads a document for a reader that has a QXmlDTDHandler and no
//  QXmlDeclHandler: where 'unparsedEntityDecl' of the one says that it is to
//  end, Qt asks the other for the words of the error, without a look
//  (qxml.cpp), and a program ended, in C++ too. For the time of the reading one
//  stands there that lets all pass and has the words of the first. By hand on
//  2026-12-26 (the ledger's P376).
struct CuteWordsOfDtd : public QXmlDefaultHandler {
  const QXmlSimpleReader *reader;
  explicit CuteWordsOfDtd(const QXmlSimpleReader *from) : reader(from) {}
  QString errorString() const override {
    const QXmlDTDHandler *dtd = reader->QXmlSimpleReader::DTDHandler();
    return dtd ? dtd->errorString() : QString();
  }
};

template <typename Read>
static bool cuteRead(QXmlSimpleReader *self, Read read) {
  if (!self->QXmlSimpleReader::DTDHandler() ||
      self->QXmlSimpleReader::declHandler())
    return read();
  CuteWordsOfDtd words(self);
  self->QXmlSimpleReader::setDeclHandler(&words);
  const bool isFine = read();
  if (self->QXmlSimpleReader::declHandler() == &words)
    self->QXmlSimpleReader::setDeclHandler(nullptr);
  return isFine;
}

//  A QXmlSimpleReader that Python can take functions over in. Every QXmlSimpleReader
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQXmlSimpleReaderCall0)(const void *, const QString *, bool *, int *);
typedef void (*CuteQXmlSimpleReaderCall1)(const void *, const QString *, bool, int *);
typedef bool (*CuteQXmlSimpleReaderCall2)(const void *, const QString *, int *);
typedef void * (*CuteQXmlSimpleReaderCall3)(const void *, const QString *, bool *, int *);
typedef void (*CuteQXmlSimpleReaderCall4)(const void *, const QString *, void *, int *);
typedef bool (*CuteQXmlSimpleReaderCall5)(const void *, const QString *, int *);
typedef void (*CuteQXmlSimpleReaderCall6)(const void *, QXmlEntityResolver *, int *);
typedef void * (*CuteQXmlSimpleReaderCall7)(const void *, int *);
typedef void (*CuteQXmlSimpleReaderCall8)(const void *, QXmlDTDHandler *, int *);
typedef void * (*CuteQXmlSimpleReaderCall9)(const void *, int *);
typedef void (*CuteQXmlSimpleReaderCall10)(const void *, QXmlContentHandler *, int *);
typedef void * (*CuteQXmlSimpleReaderCall11)(const void *, int *);
typedef void (*CuteQXmlSimpleReaderCall12)(const void *, QXmlErrorHandler *, int *);
typedef void * (*CuteQXmlSimpleReaderCall13)(const void *, int *);
typedef void (*CuteQXmlSimpleReaderCall14)(const void *, QXmlLexicalHandler *, int *);
typedef void * (*CuteQXmlSimpleReaderCall15)(const void *, int *);
typedef void (*CuteQXmlSimpleReaderCall16)(const void *, QXmlDeclHandler *, int *);
typedef void * (*CuteQXmlSimpleReaderCall17)(const void *, int *);
typedef bool (*CuteQXmlSimpleReaderCall18)(const void *, const QXmlInputSource *, int *);
typedef bool (*CuteQXmlSimpleReaderCall19)(const void *, const QXmlInputSource *, int *);
typedef bool (*CuteQXmlSimpleReaderCall20)(const void *, const QXmlInputSource *, bool, int *);
typedef bool (*CuteQXmlSimpleReaderCall21)(const void *, int *);
class CuteQXmlSimpleReader : public QXmlSimpleReader {
public:
  using QXmlSimpleReader::QXmlSimpleReader;
  void *taken[22] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK10QXmlReader7featureERK7QStringPb")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QXmlReader10setFeatureERK7QStringb")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QXmlReader10hasFeatureERK7QString")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QXmlReader8propertyERK7QStringPb")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QXmlReader11setPropertyERK7QStringPv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QXmlReader11hasPropertyERK7QString")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QXmlReader17setEntityResolverEP18QXmlEntityResolver")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QXmlReader14entityResolverEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QXmlReader13setDTDHandlerEP14QXmlDTDHandler")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QXmlReader10DTDHandlerEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QXmlReader17setContentHandlerEP18QXmlContentHandler")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QXmlReader14contentHandlerEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QXmlReader15setErrorHandlerEP16QXmlErrorHandler")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QXmlReader12errorHandlerEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QXmlReader17setLexicalHandlerEP18QXmlLexicalHandler")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QXmlReader14lexicalHandlerEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QXmlReader14setDeclHandlerEP15QXmlDeclHandler")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QXmlReader11declHandlerEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QXmlReader5parseERK15QXmlInputSource")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QXmlReader5parseEPK15QXmlInputSource")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QXmlSimpleReader5parseEPK15QXmlInputSourceb")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QXmlSimpleReader13parseContinueEv")) {
      taken[21] = call;
      return true;
    }
    return false;
  }

  //  bool QXmlSimpleReader::feature(const QString &name, bool *ok) const
  bool feature(const QString &name, bool *ok) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall0 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &name, ok, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QXmlSimpleReader::feature(name, ok);
  }

  //  void QXmlSimpleReader::setFeature(const QString &name, bool value)
  void setFeature(const QString &name, bool value) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall1 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall1>(taken[1]);
      cuteCall(this, &name, value, &cuteHandled);
      if (cuteHandled) return;
    }
    QXmlSimpleReader::setFeature(name, value);
  }

  //  bool QXmlSimpleReader::hasFeature(const QString &name) const
  bool hasFeature(const QString &name) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall2 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QXmlSimpleReader::hasFeature(name);
  }

  //  void *QXmlSimpleReader::property(const QString &name, bool *ok) const
  void *property(const QString &name, bool *ok) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall3 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, &name, ok, &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QXmlSimpleReader::property(name, ok);
  }

  //  void QXmlSimpleReader::setProperty(const QString &name, void *value)
  void setProperty(const QString &name, void *value) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall4 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall4>(taken[4]);
      cuteCall(this, &name, value, &cuteHandled);
      if (cuteHandled) return;
    }
    QXmlSimpleReader::setProperty(name, value);
  }

  //  bool QXmlSimpleReader::hasProperty(const QString &name) const
  bool hasProperty(const QString &name) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall5 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QXmlSimpleReader::hasProperty(name);
  }

  //  void QXmlSimpleReader::setEntityResolver(QXmlEntityResolver *handler)
  void setEntityResolver(QXmlEntityResolver *handler) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall6 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall6>(taken[6]);
      cuteCall(this, handler, &cuteHandled);
      if (cuteHandled) return;
    }
    QXmlSimpleReader::setEntityResolver(handler);
  }

  //  QXmlEntityResolver *QXmlSimpleReader::entityResolver() const
  QXmlEntityResolver *entityResolver() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall7 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QXmlEntityResolver *>(cuteGiven);
    }
    return QXmlSimpleReader::entityResolver();
  }

  //  void QXmlSimpleReader::setDTDHandler(QXmlDTDHandler *handler)
  void setDTDHandler(QXmlDTDHandler *handler) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall8 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall8>(taken[8]);
      cuteCall(this, handler, &cuteHandled);
      if (cuteHandled) return;
    }
    QXmlSimpleReader::setDTDHandler(handler);
  }

  //  QXmlDTDHandler *QXmlSimpleReader::DTDHandler() const
  QXmlDTDHandler *DTDHandler() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall9 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall9>(taken[9]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QXmlDTDHandler *>(cuteGiven);
    }
    return QXmlSimpleReader::DTDHandler();
  }

  //  void QXmlSimpleReader::setContentHandler(QXmlContentHandler *handler)
  void setContentHandler(QXmlContentHandler *handler) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall10 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall10>(taken[10]);
      cuteCall(this, handler, &cuteHandled);
      if (cuteHandled) return;
    }
    QXmlSimpleReader::setContentHandler(handler);
  }

  //  QXmlContentHandler *QXmlSimpleReader::contentHandler() const
  QXmlContentHandler *contentHandler() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall11 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QXmlContentHandler *>(cuteGiven);
    }
    return QXmlSimpleReader::contentHandler();
  }

  //  void QXmlSimpleReader::setErrorHandler(QXmlErrorHandler *handler)
  void setErrorHandler(QXmlErrorHandler *handler) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall12 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall12>(taken[12]);
      cuteCall(this, handler, &cuteHandled);
      if (cuteHandled) return;
    }
    QXmlSimpleReader::setErrorHandler(handler);
  }

  //  QXmlErrorHandler *QXmlSimpleReader::errorHandler() const
  QXmlErrorHandler *errorHandler() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall13 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall13>(taken[13]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QXmlErrorHandler *>(cuteGiven);
    }
    return QXmlSimpleReader::errorHandler();
  }

  //  void QXmlSimpleReader::setLexicalHandler(QXmlLexicalHandler *handler)
  void setLexicalHandler(QXmlLexicalHandler *handler) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall14 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall14>(taken[14]);
      cuteCall(this, handler, &cuteHandled);
      if (cuteHandled) return;
    }
    QXmlSimpleReader::setLexicalHandler(handler);
  }

  //  QXmlLexicalHandler *QXmlSimpleReader::lexicalHandler() const
  QXmlLexicalHandler *lexicalHandler() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall15 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall15>(taken[15]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QXmlLexicalHandler *>(cuteGiven);
    }
    return QXmlSimpleReader::lexicalHandler();
  }

  //  void QXmlSimpleReader::setDeclHandler(QXmlDeclHandler *handler)
  void setDeclHandler(QXmlDeclHandler *handler) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall16 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall16>(taken[16]);
      cuteCall(this, handler, &cuteHandled);
      if (cuteHandled) return;
    }
    QXmlSimpleReader::setDeclHandler(handler);
  }

  //  QXmlDeclHandler *QXmlSimpleReader::declHandler() const
  QXmlDeclHandler *declHandler() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall17 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall17>(taken[17]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QXmlDeclHandler *>(cuteGiven);
    }
    return QXmlSimpleReader::declHandler();
  }

  //  bool QXmlSimpleReader::parse(const QXmlInputSource &input)
  bool parse(const QXmlInputSource &input) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall18 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, &input, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return cuteRead(this, [&] {
      return QXmlSimpleReader::parse(input);
    });
  }

  //  bool QXmlSimpleReader::parse(const QXmlInputSource *input)
  bool parse(const QXmlInputSource *input) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall19 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, input, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return cuteRead(this, [&] {
      return QXmlSimpleReader::parse(input);
    });
  }

  //  bool QXmlSimpleReader::parse(const QXmlInputSource *input, bool
  //      incremental)
  bool parse(const QXmlInputSource *input, bool incremental) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall20 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, input, incremental, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return cuteRead(this, [&] {
      return QXmlSimpleReader::parse(input, incremental);
    });
  }

  //  bool QXmlSimpleReader::parseContinue()
  bool parseContinue() override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQXmlSimpleReaderCall21 cuteCall = reinterpret_cast<CuteQXmlSimpleReaderCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return cuteRead(this, [&] {
      return QXmlSimpleReader::parseContinue();
    });
  }
};

//  QXmlSimpleReader::QXmlSimpleReader()
extern "C" Q_DECL_EXPORT
QXmlSimpleReader *ritual_ZN16QXmlSimpleReaderC1Ev() {
  return new CuteQXmlSimpleReader();
}

//  QXmlSimpleReader::~QXmlSimpleReader()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXmlSimpleReaderD1Ev(QXmlSimpleReader *self) {
  delete self;
}

//  bool QXmlSimpleReader::feature(const QString &name, bool *ok) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QXmlSimpleReader7featureERK7QStringPb(
    const QXmlSimpleReader *self,
    const QString *name,
    bool *ok) {
  return self->feature(*name, ok);
}

//  void QXmlSimpleReader::setFeature(const QString &name, bool value)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXmlSimpleReader10setFeatureERK7QStringb(
    QXmlSimpleReader *self,
    const QString *name,
    bool value) {
  self->setFeature(*name, value);
}

//  bool QXmlSimpleReader::hasFeature(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QXmlSimpleReader10hasFeatureERK7QString(
    const QXmlSimpleReader *self,
    const QString *name) {
  return self->hasFeature(*name);
}

//  void *QXmlSimpleReader::property(const QString &name, bool *ok) const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK16QXmlSimpleReader8propertyERK7QStringPb(
    const QXmlSimpleReader *self,
    const QString *name,
    bool *ok) {
  return self->property(*name, ok);
}

//  void QXmlSimpleReader::setProperty(const QString &name, void *value)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXmlSimpleReader11setPropertyERK7QStringPv(
    QXmlSimpleReader *self,
    const QString *name,
    void *value) {
  self->setProperty(*name, value);
}

//  bool QXmlSimpleReader::hasProperty(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QXmlSimpleReader11hasPropertyERK7QString(
    const QXmlSimpleReader *self,
    const QString *name) {
  return self->hasProperty(*name);
}

//  void QXmlSimpleReader::setEntityResolver(QXmlEntityResolver *handler)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXmlSimpleReader17setEntityResolverEP18QXmlEntityResolver(
    QXmlSimpleReader *self,
    QXmlEntityResolver *handler) {
  self->setEntityResolver(handler);
}

//  QXmlEntityResolver *QXmlSimpleReader::entityResolver() const
extern "C" Q_DECL_EXPORT
QXmlEntityResolver *ritual_ZNK16QXmlSimpleReader14entityResolverEv(
    const QXmlSimpleReader *self) {
  return self->entityResolver();
}

//  void QXmlSimpleReader::setDTDHandler(QXmlDTDHandler *handler)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXmlSimpleReader13setDTDHandlerEP14QXmlDTDHandler(
    QXmlSimpleReader *self,
    QXmlDTDHandler *handler) {
  self->setDTDHandler(handler);
}

//  QXmlDTDHandler *QXmlSimpleReader::DTDHandler() const
extern "C" Q_DECL_EXPORT
QXmlDTDHandler *ritual_ZNK16QXmlSimpleReader10DTDHandlerEv(
    const QXmlSimpleReader *self) {
  return self->DTDHandler();
}

//  void QXmlSimpleReader::setContentHandler(QXmlContentHandler *handler)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXmlSimpleReader17setContentHandlerEP18QXmlContentHandler(
    QXmlSimpleReader *self,
    QXmlContentHandler *handler) {
  self->setContentHandler(handler);
}

//  QXmlContentHandler *QXmlSimpleReader::contentHandler() const
extern "C" Q_DECL_EXPORT
QXmlContentHandler *ritual_ZNK16QXmlSimpleReader14contentHandlerEv(
    const QXmlSimpleReader *self) {
  return self->contentHandler();
}

//  void QXmlSimpleReader::setErrorHandler(QXmlErrorHandler *handler)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXmlSimpleReader15setErrorHandlerEP16QXmlErrorHandler(
    QXmlSimpleReader *self,
    QXmlErrorHandler *handler) {
  self->setErrorHandler(handler);
}

//  QXmlErrorHandler *QXmlSimpleReader::errorHandler() const
extern "C" Q_DECL_EXPORT
QXmlErrorHandler *ritual_ZNK16QXmlSimpleReader12errorHandlerEv(
    const QXmlSimpleReader *self) {
  return self->errorHandler();
}

//  void QXmlSimpleReader::setLexicalHandler(QXmlLexicalHandler *handler)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXmlSimpleReader17setLexicalHandlerEP18QXmlLexicalHandler(
    QXmlSimpleReader *self,
    QXmlLexicalHandler *handler) {
  self->setLexicalHandler(handler);
}

//  QXmlLexicalHandler *QXmlSimpleReader::lexicalHandler() const
extern "C" Q_DECL_EXPORT
QXmlLexicalHandler *ritual_ZNK16QXmlSimpleReader14lexicalHandlerEv(
    const QXmlSimpleReader *self) {
  return self->lexicalHandler();
}

//  void QXmlSimpleReader::setDeclHandler(QXmlDeclHandler *handler)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXmlSimpleReader14setDeclHandlerEP15QXmlDeclHandler(
    QXmlSimpleReader *self,
    QXmlDeclHandler *handler) {
  self->setDeclHandler(handler);
}

//  QXmlDeclHandler *QXmlSimpleReader::declHandler() const
extern "C" Q_DECL_EXPORT
QXmlDeclHandler *ritual_ZNK16QXmlSimpleReader11declHandlerEv(
    const QXmlSimpleReader *self) {
  return self->declHandler();
}

//  bool QXmlSimpleReader::parse(const QXmlInputSource &input)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QXmlSimpleReader5parseERK15QXmlInputSource(
    QXmlSimpleReader *self,
    const QXmlInputSource *input) {
  return self->parse(*input);
}

//  bool QXmlSimpleReader::parse(const QXmlInputSource *input)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QXmlSimpleReader5parseEPK15QXmlInputSource(
    QXmlSimpleReader *self,
    const QXmlInputSource *input) {
  return self->parse(input);
}

//  bool QXmlSimpleReader::parse(const QXmlInputSource *input, bool
//      incremental)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QXmlSimpleReader5parseEPK15QXmlInputSourceb(
    QXmlSimpleReader *self,
    const QXmlInputSource *input,
    bool incremental) {
  return self->parse(input, incremental);
}

//  bool QXmlSimpleReader::parseContinue()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QXmlSimpleReader13parseContinueEv(QXmlSimpleReader *self) {
  return self->parseContinue();
}

//  a Python function taken by a CuteQXmlSimpleReader, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QXmlSimpleReader(
    QXmlSimpleReader *self,
    const char *key,
    void *call) {
  return static_cast<CuteQXmlSimpleReader *>(self)->take(key, call);
}

//  the QMetaType of QXmlSimpleReader, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlSimpleReader() {
  return new QMetaType(QMetaType::fromType<QXmlSimpleReader>());
}

//  bool QXmlSimpleReader::feature(const QString &name, bool *ok) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK16QXmlSimpleReader7featureERK7QStringPb(
    const QXmlSimpleReader *self,
    const QString *name,
    bool *ok) {
  return self->QXmlSimpleReader::feature(*name, ok);
}

//  void QXmlSimpleReader::setFeature(const QString &name, bool value)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QXmlSimpleReader10setFeatureERK7QStringb(
    QXmlSimpleReader *self,
    const QString *name,
    bool value) {
  self->QXmlSimpleReader::setFeature(*name, value);
}

//  bool QXmlSimpleReader::hasFeature(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK16QXmlSimpleReader10hasFeatureERK7QString(
    const QXmlSimpleReader *self,
    const QString *name) {
  return self->QXmlSimpleReader::hasFeature(*name);
}

//  void *QXmlSimpleReader::property(const QString &name, bool *ok) const
extern "C" Q_DECL_EXPORT
void *ritual_own_ZNK16QXmlSimpleReader8propertyERK7QStringPb(
    const QXmlSimpleReader *self,
    const QString *name,
    bool *ok) {
  return self->QXmlSimpleReader::property(*name, ok);
}

//  void QXmlSimpleReader::setProperty(const QString &name, void *value)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QXmlSimpleReader11setPropertyERK7QStringPv(
    QXmlSimpleReader *self,
    const QString *name,
    void *value) {
  self->QXmlSimpleReader::setProperty(*name, value);
}

//  bool QXmlSimpleReader::hasProperty(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK16QXmlSimpleReader11hasPropertyERK7QString(
    const QXmlSimpleReader *self,
    const QString *name) {
  return self->QXmlSimpleReader::hasProperty(*name);
}

//  void QXmlSimpleReader::setEntityResolver(QXmlEntityResolver *handler)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QXmlSimpleReader17setEntityResolverEP18QXmlEntityResolver(
    QXmlSimpleReader *self,
    QXmlEntityResolver *handler) {
  self->QXmlSimpleReader::setEntityResolver(handler);
}

//  QXmlEntityResolver *QXmlSimpleReader::entityResolver() const
extern "C" Q_DECL_EXPORT
QXmlEntityResolver *ritual_own_ZNK16QXmlSimpleReader14entityResolverEv(
    const QXmlSimpleReader *self) {
  return self->QXmlSimpleReader::entityResolver();
}

//  void QXmlSimpleReader::setDTDHandler(QXmlDTDHandler *handler)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QXmlSimpleReader13setDTDHandlerEP14QXmlDTDHandler(
    QXmlSimpleReader *self,
    QXmlDTDHandler *handler) {
  self->QXmlSimpleReader::setDTDHandler(handler);
}

//  QXmlDTDHandler *QXmlSimpleReader::DTDHandler() const
extern "C" Q_DECL_EXPORT
QXmlDTDHandler *ritual_own_ZNK16QXmlSimpleReader10DTDHandlerEv(
    const QXmlSimpleReader *self) {
  return self->QXmlSimpleReader::DTDHandler();
}

//  void QXmlSimpleReader::setContentHandler(QXmlContentHandler *handler)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QXmlSimpleReader17setContentHandlerEP18QXmlContentHandler(
    QXmlSimpleReader *self,
    QXmlContentHandler *handler) {
  self->QXmlSimpleReader::setContentHandler(handler);
}

//  QXmlContentHandler *QXmlSimpleReader::contentHandler() const
extern "C" Q_DECL_EXPORT
QXmlContentHandler *ritual_own_ZNK16QXmlSimpleReader14contentHandlerEv(
    const QXmlSimpleReader *self) {
  return self->QXmlSimpleReader::contentHandler();
}

//  void QXmlSimpleReader::setErrorHandler(QXmlErrorHandler *handler)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QXmlSimpleReader15setErrorHandlerEP16QXmlErrorHandler(
    QXmlSimpleReader *self,
    QXmlErrorHandler *handler) {
  self->QXmlSimpleReader::setErrorHandler(handler);
}

//  QXmlErrorHandler *QXmlSimpleReader::errorHandler() const
extern "C" Q_DECL_EXPORT
QXmlErrorHandler *ritual_own_ZNK16QXmlSimpleReader12errorHandlerEv(
    const QXmlSimpleReader *self) {
  return self->QXmlSimpleReader::errorHandler();
}

//  void QXmlSimpleReader::setLexicalHandler(QXmlLexicalHandler *handler)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QXmlSimpleReader17setLexicalHandlerEP18QXmlLexicalHandler(
    QXmlSimpleReader *self,
    QXmlLexicalHandler *handler) {
  self->QXmlSimpleReader::setLexicalHandler(handler);
}

//  QXmlLexicalHandler *QXmlSimpleReader::lexicalHandler() const
extern "C" Q_DECL_EXPORT
QXmlLexicalHandler *ritual_own_ZNK16QXmlSimpleReader14lexicalHandlerEv(
    const QXmlSimpleReader *self) {
  return self->QXmlSimpleReader::lexicalHandler();
}

//  void QXmlSimpleReader::setDeclHandler(QXmlDeclHandler *handler)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QXmlSimpleReader14setDeclHandlerEP15QXmlDeclHandler(
    QXmlSimpleReader *self,
    QXmlDeclHandler *handler) {
  self->QXmlSimpleReader::setDeclHandler(handler);
}

//  QXmlDeclHandler *QXmlSimpleReader::declHandler() const
extern "C" Q_DECL_EXPORT
QXmlDeclHandler *ritual_own_ZNK16QXmlSimpleReader11declHandlerEv(
    const QXmlSimpleReader *self) {
  return self->QXmlSimpleReader::declHandler();
}

//  bool QXmlSimpleReader::parse(const QXmlInputSource &input)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN16QXmlSimpleReader5parseERK15QXmlInputSource(
    QXmlSimpleReader *self,
    const QXmlInputSource *input) {
  return cuteRead(self, [&] {
    return self->QXmlSimpleReader::parse(*input);
  });
}

//  bool QXmlSimpleReader::parse(const QXmlInputSource *input)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN16QXmlSimpleReader5parseEPK15QXmlInputSource(
    QXmlSimpleReader *self,
    const QXmlInputSource *input) {
  return cuteRead(self, [&] {
    return self->QXmlSimpleReader::parse(input);
  });
}

//  bool QXmlSimpleReader::parse(const QXmlInputSource *input, bool
//      incremental)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN16QXmlSimpleReader5parseEPK15QXmlInputSourceb(
    QXmlSimpleReader *self,
    const QXmlInputSource *input,
    bool incremental) {
  return cuteRead(self, [&] {
    return self->QXmlSimpleReader::parse(input, incremental);
  });
}

//  bool QXmlSimpleReader::parseContinue()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN16QXmlSimpleReader13parseContinueEv(
    QXmlSimpleReader *self) {
  return cuteRead(self, [&] {
    return self->QXmlSimpleReader::parseContinue();
  });
}
