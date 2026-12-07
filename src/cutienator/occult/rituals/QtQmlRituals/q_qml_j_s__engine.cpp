//  Written by hand on 2026-11-25 from
//  QtQml/6.12.0/QtQml/private/qqmljsengine_p.h, Qt 6.12.0, from Qt's
//  source. Kept as it is when the generator runs again.
//  Qt's library offers nothing of this class by name: it has no
//  virtual function and its functions are all inline. Not written: the
//  constructor, and 'comments', which gives a QList.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/private/qqmljsengine_p.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringview.h>

//  void QQmlJS::Engine::setCode(const QString &code)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS6Engine7setCodeERK7QString(
    QQmlJS::Engine *self,
    const QString *code) {
  self->setCode(*code);
}

//  const QString &QQmlJS::Engine::code() const
extern "C" Q_DECL_EXPORT
const QString *ritual_ZNK6QQmlJS6Engine4codeEv(
    const QQmlJS::Engine *self) {
  return &(self->code());
}

//  void QQmlJS::Engine::addComment(int pos, int len, int line, int col)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS6Engine10addCommentEiiii(
    QQmlJS::Engine *self,
    int pos,
    int len,
    int line,
    int col) {
  self->addComment(pos, len, line, col);
}

//  Lexer *QQmlJS::Engine::lexer() const
extern "C" Q_DECL_EXPORT
QQmlJS::Lexer *ritual_ZNK6QQmlJS6Engine5lexerEv(
    const QQmlJS::Engine *self) {
  return self->lexer();
}

//  void QQmlJS::Engine::setLexer(Lexer *lexer)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS6Engine8setLexerEPNS_5LexerE(
    QQmlJS::Engine *self,
    QQmlJS::Lexer *lexer) {
  self->setLexer(lexer);
}

//  Directives *QQmlJS::Engine::directives() const
extern "C" Q_DECL_EXPORT
QQmlJS::Directives *ritual_ZNK6QQmlJS6Engine10directivesEv(
    const QQmlJS::Engine *self) {
  return self->directives();
}

//  void QQmlJS::Engine::setDirectives(Directives *directives)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS6Engine13setDirectivesEPNS_10DirectivesE(
    QQmlJS::Engine *self,
    QQmlJS::Directives *directives) {
  self->setDirectives(directives);
}

//  MemoryPool *QQmlJS::Engine::pool()
extern "C" Q_DECL_EXPORT
QQmlJS::MemoryPool *ritual_ZN6QQmlJS6Engine4poolEv(
    QQmlJS::Engine *self) {
  return self->pool();
}

//  const MemoryPool *QQmlJS::Engine::pool() const
extern "C" Q_DECL_EXPORT
const QQmlJS::MemoryPool *ritual_ZNK6QQmlJS6Engine4poolEv(
    const QQmlJS::Engine *self) {
  return self->pool();
}

//  QStringView QQmlJS::Engine::midRef(int position, int size)
extern "C" Q_DECL_EXPORT
QStringView *ritual_ZN6QQmlJS6Engine6midRefEii(
    QQmlJS::Engine *self,
    int position,
    int size) {
  return new QStringView(self->midRef(position, size));
}

//  QStringView QQmlJS::Engine::newStringRef(const QString &text)
extern "C" Q_DECL_EXPORT
QStringView *ritual_ZN6QQmlJS6Engine12newStringRefERK7QString(
    QQmlJS::Engine *self,
    const QString *text) {
  return new QStringView(self->newStringRef(*text));
}

//  QStringView QQmlJS::Engine::newStringRef(const QChar *chars, int
//      size)
extern "C" Q_DECL_EXPORT
QStringView *ritual_ZN6QQmlJS6Engine12newStringRefEPK5QChari(
    QQmlJS::Engine *self,
    const QChar *chars,
    int size) {
  return new QStringView(self->newStringRef(chars, size));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/QtQml>
#include <QtQml/private/qqmljssourcelocation_p.h>
#include <QtCore/qlist.h>

//  QQmlJS::Engine::Engine()
extern "C" Q_DECL_EXPORT
QQmlJS::Engine *ritual_ZN6QQmlJS6EngineC1Ev() {
  return new QQmlJS::Engine();
}

//  reads the data member Directives * QQmlJS::Engine::_directives
extern "C" Q_DECL_EXPORT
QQmlJS::Directives *ritual_get_6QQmlJS6Engine11_directives(
    QQmlJS::Engine *self) {
  return self->_directives;
}

//  writes the data member Directives * QQmlJS::Engine::_directives
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS6Engine11_directives(
    QQmlJS::Engine *self,
    QQmlJS::Directives *value) {
  self->_directives = value;
}

//  reads the data member QList<SourceLocation> QQmlJS::Engine::_comments
extern "C" Q_DECL_EXPORT
QList<QQmlJS::SourceLocation> *ritual_get_6QQmlJS6Engine9_comments(
    QQmlJS::Engine *self) {
  return &self->_comments;
}

//  writes the data member QList<SourceLocation> QQmlJS::Engine::_comments
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS6Engine9_comments(
    QQmlJS::Engine *self,
    const QList<QQmlJS::SourceLocation> *value) {
  self->_comments = *value;
}

//  reads the data member QStringList QQmlJS::Engine::_extraCode
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_6QQmlJS6Engine10_extraCode(QQmlJS::Engine *self) {
  return &self->_extraCode;
}

//  writes the data member QStringList QQmlJS::Engine::_extraCode
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS6Engine10_extraCode(
    QQmlJS::Engine *self,
    const QList<QString> *value) {
  self->_extraCode = *value;
}

//  reads the data member QString QQmlJS::Engine::_code
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS6Engine5_code(QQmlJS::Engine *self) {
  return new QString(self->_code);
}

//  writes the data member QString QQmlJS::Engine::_code
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS6Engine5_code(
    QQmlJS::Engine *self,
    const QString *value) {
  self->_code = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  QList<SourceLocation> QQmlJS::Engine::comments() const
extern "C" Q_DECL_EXPORT
QList<QQmlJS::SourceLocation> *ritual_ZNK6QQmlJS6Engine8commentsEv(
    const QQmlJS::Engine *self) {
  return new QList<QQmlJS::SourceLocation>(self->comments());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::Engine, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_Engine() {
  return new QMetaType(QMetaType::fromType<QQmlJS::Engine>());
}
