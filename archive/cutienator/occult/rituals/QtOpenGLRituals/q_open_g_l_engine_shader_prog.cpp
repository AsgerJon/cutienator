//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/6.12.0/QtOpenGL/private/qopenglengineshadermanager_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpenGL/QtOpenGL>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qopenglengineshadermanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QOpenGLEngineShaderProg::QOpenGLEngineShaderProg()
extern "C" Q_DECL_EXPORT
QOpenGLEngineShaderProg *ritual_ZN23QOpenGLEngineShaderProgC1Ev() {
  return new QOpenGLEngineShaderProg();
}

//  QOpenGLEngineShaderProg::~QOpenGLEngineShaderProg()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QOpenGLEngineShaderProgD1Ev(QOpenGLEngineShaderProg *self) {
  delete self;
}

//  bool QOpenGLEngineShaderProg::operator==(const QOpenGLEngineShaderProg
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QOpenGLEngineShaderProgeqERKS_(
    const QOpenGLEngineShaderProg *self,
    const QOpenGLEngineShaderProg *other) {
  return self->operator==(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QOpenGLEngineShaderProg::QOpenGLEngineShaderProg(const
//      QOpenGLEngineShaderProg &other)
extern "C" Q_DECL_EXPORT
QOpenGLEngineShaderProg *ritual_ZN23QOpenGLEngineShaderProgC1ERKS_(
    const QOpenGLEngineShaderProg *other) {
  return new QOpenGLEngineShaderProg(*other);
}

//  reads the data member QOpenGLEngineSharedShaders::SnippetName
//      QOpenGLEngineShaderProg::mainVertexShader
extern "C" Q_DECL_EXPORT
QOpenGLEngineSharedShaders::SnippetName ritual_get_23QOpenGLEngineShaderProg16mainVertexShader(
    QOpenGLEngineShaderProg *self) {
  return self->mainVertexShader;
}

//  writes the data member QOpenGLEngineSharedShaders::SnippetName
//      QOpenGLEngineShaderProg::mainVertexShader
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLEngineShaderProg16mainVertexShader(
    QOpenGLEngineShaderProg *self,
    QOpenGLEngineSharedShaders::SnippetName value) {
  self->mainVertexShader = value;
}

//  reads the data member QOpenGLEngineSharedShaders::SnippetName
//      QOpenGLEngineShaderProg::positionVertexShader
extern "C" Q_DECL_EXPORT
QOpenGLEngineSharedShaders::SnippetName ritual_get_23QOpenGLEngineShaderProg20positionVertexShader(
    QOpenGLEngineShaderProg *self) {
  return self->positionVertexShader;
}

//  writes the data member QOpenGLEngineSharedShaders::SnippetName
//      QOpenGLEngineShaderProg::positionVertexShader
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLEngineShaderProg20positionVertexShader(
    QOpenGLEngineShaderProg *self,
    QOpenGLEngineSharedShaders::SnippetName value) {
  self->positionVertexShader = value;
}

//  reads the data member QOpenGLEngineSharedShaders::SnippetName
//      QOpenGLEngineShaderProg::mainFragShader
extern "C" Q_DECL_EXPORT
QOpenGLEngineSharedShaders::SnippetName ritual_get_23QOpenGLEngineShaderProg14mainFragShader(
    QOpenGLEngineShaderProg *self) {
  return self->mainFragShader;
}

//  writes the data member QOpenGLEngineSharedShaders::SnippetName
//      QOpenGLEngineShaderProg::mainFragShader
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLEngineShaderProg14mainFragShader(
    QOpenGLEngineShaderProg *self,
    QOpenGLEngineSharedShaders::SnippetName value) {
  self->mainFragShader = value;
}

//  reads the data member QOpenGLEngineSharedShaders::SnippetName
//      QOpenGLEngineShaderProg::srcPixelFragShader
extern "C" Q_DECL_EXPORT
QOpenGLEngineSharedShaders::SnippetName ritual_get_23QOpenGLEngineShaderProg18srcPixelFragShader(
    QOpenGLEngineShaderProg *self) {
  return self->srcPixelFragShader;
}

//  writes the data member QOpenGLEngineSharedShaders::SnippetName
//      QOpenGLEngineShaderProg::srcPixelFragShader
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLEngineShaderProg18srcPixelFragShader(
    QOpenGLEngineShaderProg *self,
    QOpenGLEngineSharedShaders::SnippetName value) {
  self->srcPixelFragShader = value;
}

//  reads the data member QOpenGLEngineSharedShaders::SnippetName
//      QOpenGLEngineShaderProg::maskFragShader
extern "C" Q_DECL_EXPORT
QOpenGLEngineSharedShaders::SnippetName ritual_get_23QOpenGLEngineShaderProg14maskFragShader(
    QOpenGLEngineShaderProg *self) {
  return self->maskFragShader;
}

//  writes the data member QOpenGLEngineSharedShaders::SnippetName
//      QOpenGLEngineShaderProg::maskFragShader
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLEngineShaderProg14maskFragShader(
    QOpenGLEngineShaderProg *self,
    QOpenGLEngineSharedShaders::SnippetName value) {
  self->maskFragShader = value;
}

//  reads the data member QOpenGLEngineSharedShaders::SnippetName
//      QOpenGLEngineShaderProg::compositionFragShader
extern "C" Q_DECL_EXPORT
QOpenGLEngineSharedShaders::SnippetName ritual_get_23QOpenGLEngineShaderProg21compositionFragShader(
    QOpenGLEngineShaderProg *self) {
  return self->compositionFragShader;
}

//  writes the data member QOpenGLEngineSharedShaders::SnippetName
//      QOpenGLEngineShaderProg::compositionFragShader
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLEngineShaderProg21compositionFragShader(
    QOpenGLEngineShaderProg *self,
    QOpenGLEngineSharedShaders::SnippetName value) {
  self->compositionFragShader = value;
}

//  reads the data member QByteArray
//      QOpenGLEngineShaderProg::customStageSource
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_23QOpenGLEngineShaderProg17customStageSource(
    QOpenGLEngineShaderProg *self) {
  return &self->customStageSource;
}

//  writes the data member QByteArray
//      QOpenGLEngineShaderProg::customStageSource
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLEngineShaderProg17customStageSource(
    QOpenGLEngineShaderProg *self,
    const QByteArray *value) {
  self->customStageSource = *value;
}

//  reads the data member QOpenGLShaderProgram *
//      QOpenGLEngineShaderProg::program
extern "C" Q_DECL_EXPORT
QOpenGLShaderProgram *ritual_get_23QOpenGLEngineShaderProg7program(
    QOpenGLEngineShaderProg *self) {
  return self->program;
}

//  writes the data member QOpenGLShaderProgram *
//      QOpenGLEngineShaderProg::program
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLEngineShaderProg7program(
    QOpenGLEngineShaderProg *self,
    QOpenGLShaderProgram *value) {
  self->program = value;
}

//  reads the data member QList<uint>
//      QOpenGLEngineShaderProg::uniformLocations
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_23QOpenGLEngineShaderProg16uniformLocations(
    QOpenGLEngineShaderProg *self) {
  return &self->uniformLocations;
}

//  writes the data member QList<uint>
//      QOpenGLEngineShaderProg::uniformLocations
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLEngineShaderProg16uniformLocations(
    QOpenGLEngineShaderProg *self,
    const QList<unsigned int> *value) {
  self->uniformLocations = *value;
}

//  reads the data member bool QOpenGLEngineShaderProg::useTextureCoords
extern "C" Q_DECL_EXPORT
bool ritual_get_23QOpenGLEngineShaderProg16useTextureCoords(
    QOpenGLEngineShaderProg *self) {
  return self->useTextureCoords;
}

//  writes the data member bool QOpenGLEngineShaderProg::useTextureCoords
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLEngineShaderProg16useTextureCoords(
    QOpenGLEngineShaderProg *self,
    bool value) {
  self->useTextureCoords = value;
}

//  reads the data member bool QOpenGLEngineShaderProg::useOpacityAttribute
extern "C" Q_DECL_EXPORT
bool ritual_get_23QOpenGLEngineShaderProg19useOpacityAttribute(
    QOpenGLEngineShaderProg *self) {
  return self->useOpacityAttribute;
}

//  writes the data member bool QOpenGLEngineShaderProg::useOpacityAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLEngineShaderProg19useOpacityAttribute(
    QOpenGLEngineShaderProg *self,
    bool value) {
  self->useOpacityAttribute = value;
}

//  reads the data member bool QOpenGLEngineShaderProg::usePmvMatrixAttribute
extern "C" Q_DECL_EXPORT
bool ritual_get_23QOpenGLEngineShaderProg21usePmvMatrixAttribute(
    QOpenGLEngineShaderProg *self) {
  return self->usePmvMatrixAttribute;
}

//  writes the data member bool
//      QOpenGLEngineShaderProg::usePmvMatrixAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLEngineShaderProg21usePmvMatrixAttribute(
    QOpenGLEngineShaderProg *self,
    bool value) {
  self->usePmvMatrixAttribute = value;
}

//  QList<QOpenGLEngineShaderProg *>::QList()
extern "C" Q_DECL_EXPORT
QList<QOpenGLEngineShaderProg *> *ritual_list_make_QOpenGLEngineShaderProg_ptr() {
  return new QList<QOpenGLEngineShaderProg *>();
}

//  void QList<QOpenGLEngineShaderProg *>::append(const
//      QOpenGLEngineShaderProg * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QOpenGLEngineShaderProg_ptr(
    QList<QOpenGLEngineShaderProg *> *self,
    QOpenGLEngineShaderProg *element) {
  self->append(element);
}

//  qsizetype QList<QOpenGLEngineShaderProg *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QOpenGLEngineShaderProg_ptr(
    const QList<QOpenGLEngineShaderProg *> *self) {
  return self->size();
}

//  const QOpenGLEngineShaderProg * &QList<QOpenGLEngineShaderProg
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QOpenGLEngineShaderProg *ritual_list_at_QOpenGLEngineShaderProg_ptr(
    const QList<QOpenGLEngineShaderProg *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QOpenGLEngineShaderProg *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QOpenGLEngineShaderProg_ptr(
    QList<QOpenGLEngineShaderProg *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpenGLEngineShaderProg, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLEngineShaderProg() {
  return new QMetaType(QMetaType::fromType<QOpenGLEngineShaderProg>());
}

//  the QMetaType of QList<QOpenGLEngineShaderProg *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QOpenGLEngineShaderProg_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QOpenGLEngineShaderProg *>>());
}

//  the QMetaSequence of QList<QOpenGLEngineShaderProg *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QOpenGLEngineShaderProg_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QOpenGLEngineShaderProg *>>());
}
