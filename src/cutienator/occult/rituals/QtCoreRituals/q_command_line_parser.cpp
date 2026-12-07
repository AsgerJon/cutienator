//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcommandlineparser.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(commandlineparser)
#if QT_CONFIG(commandlineparser)
#include <QtCore/qcommandlineparser.h>
#include <QtCore/qstring.h>
#if QT_CONFIG(commandlineparser)
#include <QtCore/qcommandlineoption.h>
#endif
#include <QtCore/qlist.h>

//  QString QCommandLineParser::tr(const char *sourceText, const char
//      *disambiguation, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QCommandLineParser2trEPKcS1_i(
    const char *sourceText,
    const char *disambiguation,
    int n) {
  return new QString(QCommandLineParser::tr(sourceText, disambiguation, n));
}

//  QCommandLineParser::QCommandLineParser()
extern "C" Q_DECL_EXPORT
QCommandLineParser *ritual_ZN18QCommandLineParserC1Ev() {
  return new QCommandLineParser();
}

//  QCommandLineParser::~QCommandLineParser()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCommandLineParserD1Ev(QCommandLineParser *self) {
  delete self;
}

//  void
//      QCommandLineParser::setSingleDashWordOptionMode(SingleDashWordOptionM
//      ode parsingMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCommandLineParser27setSingleDashWordOptionModeENS_24SingleDashWordOptionModeE(
    QCommandLineParser *self,
    QCommandLineParser::SingleDashWordOptionMode parsingMode) {
  self->setSingleDashWordOptionMode(parsingMode);
}

//  void QCommandLineParser::setOptionsAfterPositionalArgumentsMode(OptionsAf
//      terPositionalArgumentsMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCommandLineParser38setOptionsAfterPositionalArgumentsModeENS_35OptionsAfterPositionalArgumentsModeE(
    QCommandLineParser *self,
    QCommandLineParser::OptionsAfterPositionalArgumentsMode mode) {
  self->setOptionsAfterPositionalArgumentsMode(mode);
}

//  bool QCommandLineParser::addOption(const QCommandLineOption
//      &commandLineOption)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QCommandLineParser9addOptionERK18QCommandLineOption(
    QCommandLineParser *self,
    const QCommandLineOption *commandLineOption) {
  return self->addOption(*commandLineOption);
}

//  bool QCommandLineParser::addOptions(const QList<QCommandLineOption>
//      &options)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QCommandLineParser10addOptionsERK5QListI18QCommandLineOptionE(
    QCommandLineParser *self,
    const QList<QCommandLineOption> *options) {
  return self->addOptions(*options);
}

//  QCommandLineOption QCommandLineParser::addVersionOption()
extern "C" Q_DECL_EXPORT
QCommandLineOption *ritual_ZN18QCommandLineParser16addVersionOptionEv(
    QCommandLineParser *self) {
  return new QCommandLineOption(self->addVersionOption());
}

//  QCommandLineOption QCommandLineParser::addHelpOption()
extern "C" Q_DECL_EXPORT
QCommandLineOption *ritual_ZN18QCommandLineParser13addHelpOptionEv(
    QCommandLineParser *self) {
  return new QCommandLineOption(self->addHelpOption());
}

//  void QCommandLineParser::setApplicationDescription(const QString
//      &description)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCommandLineParser25setApplicationDescriptionERK7QString(
    QCommandLineParser *self,
    const QString *description) {
  self->setApplicationDescription(*description);
}

//  QString QCommandLineParser::applicationDescription() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QCommandLineParser22applicationDescriptionEv(
    const QCommandLineParser *self) {
  return new QString(self->applicationDescription());
}

//  void QCommandLineParser::addPositionalArgument(const QString &name, const
//      QString &description, const QString &syntax)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCommandLineParser21addPositionalArgumentERK7QStringS2_S2_(
    QCommandLineParser *self,
    const QString *name,
    const QString *description,
    const QString *syntax) {
  self->addPositionalArgument(*name, *description, *syntax);
}

//  void QCommandLineParser::clearPositionalArguments()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCommandLineParser24clearPositionalArgumentsEv(
    QCommandLineParser *self) {
  self->clearPositionalArguments();
}

//  void QCommandLineParser::process(const QStringList &arguments)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCommandLineParser7processERK5QListI7QStringE(
    QCommandLineParser *self,
    const QList<QString> *arguments) {
  self->process(*arguments);
}

//  void QCommandLineParser::process(const QCoreApplication &app)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCommandLineParser7processERK16QCoreApplication(
    QCommandLineParser *self,
    const QCoreApplication *app) {
  self->process(*app);
}

//  bool QCommandLineParser::parse(const QStringList &arguments)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QCommandLineParser5parseERK5QListI7QStringE(
    QCommandLineParser *self,
    const QList<QString> *arguments) {
  return self->parse(*arguments);
}

//  QString QCommandLineParser::errorText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QCommandLineParser9errorTextEv(
    const QCommandLineParser *self) {
  return new QString(self->errorText());
}

//  bool QCommandLineParser::isSet(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QCommandLineParser5isSetERK7QString(
    const QCommandLineParser *self,
    const QString *name) {
  return self->isSet(*name);
}

//  QString QCommandLineParser::value(const QString &name) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QCommandLineParser5valueERK7QString(
    const QCommandLineParser *self,
    const QString *name) {
  return new QString(self->value(*name));
}

//  QStringList QCommandLineParser::values(const QString &name) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK18QCommandLineParser6valuesERK7QString(
    const QCommandLineParser *self,
    const QString *name) {
  return new QList<QString>(self->values(*name));
}

//  bool QCommandLineParser::isSet(const QCommandLineOption &option) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QCommandLineParser5isSetERK18QCommandLineOption(
    const QCommandLineParser *self,
    const QCommandLineOption *option) {
  return self->isSet(*option);
}

//  QString QCommandLineParser::value(const QCommandLineOption &option) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QCommandLineParser5valueERK18QCommandLineOption(
    const QCommandLineParser *self,
    const QCommandLineOption *option) {
  return new QString(self->value(*option));
}

//  QStringList QCommandLineParser::values(const QCommandLineOption &option)
//      const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK18QCommandLineParser6valuesERK18QCommandLineOption(
    const QCommandLineParser *self,
    const QCommandLineOption *option) {
  return new QList<QString>(self->values(*option));
}

//  QStringList QCommandLineParser::positionalArguments() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK18QCommandLineParser19positionalArgumentsEv(
    const QCommandLineParser *self) {
  return new QList<QString>(self->positionalArguments());
}

//  QStringList QCommandLineParser::optionNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK18QCommandLineParser11optionNamesEv(
    const QCommandLineParser *self) {
  return new QList<QString>(self->optionNames());
}

//  QStringList QCommandLineParser::unknownOptionNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK18QCommandLineParser18unknownOptionNamesEv(
    const QCommandLineParser *self) {
  return new QList<QString>(self->unknownOptionNames());
}

//  void QCommandLineParser::showVersion()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCommandLineParser11showVersionEv(QCommandLineParser *self) {
  self->showVersion();
}

//  void QCommandLineParser::showHelp(int exitCode)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCommandLineParser8showHelpEi(
    QCommandLineParser *self,
    int exitCode) {
  self->showHelp(exitCode);
}

//  QString QCommandLineParser::helpText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QCommandLineParser8helpTextEv(
    const QCommandLineParser *self) {
  return new QString(self->helpText());
}

//  void QCommandLineParser::showMessageAndExit(MessageType type, const
//      QString &message, int exitCode)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCommandLineParser18showMessageAndExitENS_11MessageTypeERK7QStringi(
    QCommandLineParser::MessageType type,
    const QString *message,
    int exitCode) {
  QCommandLineParser::showMessageAndExit(type, *message, exitCode);
}

#endif  // QT_CONFIG(commandlineparser)
#endif  // QT_CONFIG(commandlineparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(commandlineparser)
#if QT_CONFIG(commandlineparser)

//  reads the data member QCommandLineParserPrivate *const
//      QCommandLineParser::d
extern "C" Q_DECL_EXPORT
QCommandLineParserPrivate *ritual_get_18QCommandLineParser1d(
    QCommandLineParser *self) {
  return self->d;
}

#endif  // QT_CONFIG(commandlineparser)
#endif  // QT_CONFIG(commandlineparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(commandlineparser)
#if QT_CONFIG(commandlineparser)

//  the QMetaType of QCommandLineParser, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCommandLineParser() {
  return new QMetaType(QMetaType::fromType<QCommandLineParser>());
}

#endif  // QT_CONFIG(commandlineparser)
#endif  // QT_CONFIG(commandlineparser)
