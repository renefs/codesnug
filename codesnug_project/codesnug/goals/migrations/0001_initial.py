# -*- coding: utf-8 -*-
from south.utils import datetime_utils as datetime
from south.db import db
from south.v2 import SchemaMigration
from django.db import models


class Migration(SchemaMigration):

    def forwards(self, orm):
        # Adding model 'Tag'
        db.create_table(u'goals_tag', (
            (u'id', self.gf('django.db.models.fields.AutoField')(primary_key=True)),
            ('title', self.gf('django.db.models.fields.CharField')(max_length=50)),
            ('owner', self.gf('django.db.models.fields.related.ForeignKey')(related_name='owned_tags', to=orm['users.MyUser'])),
            ('uuid', self.gf('uuidfield.fields.UUIDField')(unique=True, max_length=32, blank=True)),
        ))
        db.send_create_signal(u'goals', ['Tag'])

        # Adding unique constraint on 'Tag', fields ['title', 'owner']
        db.create_unique(u'goals_tag', ['title', 'owner_id'])

        # Adding model 'Workspace'
        db.create_table(u'goals_workspace', (
            (u'id', self.gf('django.db.models.fields.AutoField')(primary_key=True)),
            ('owner', self.gf('django.db.models.fields.related.ForeignKey')(related_name='owned_workspaces', to=orm['users.MyUser'])),
            ('title', self.gf('django.db.models.fields.CharField')(max_length=200)),
            ('description', self.gf('django.db.models.fields.TextField')(blank=True)),
            ('created_at', self.gf('django.db.models.fields.DateTimeField')(auto_now_add=True, blank=True)),
            ('uuid', self.gf('uuidfield.fields.UUIDField')(unique=True, max_length=32, blank=True)),
        ))
        db.send_create_signal(u'goals', ['Workspace'])

        # Adding unique constraint on 'Workspace', fields ['title', 'owner']
        db.create_unique(u'goals_workspace', ['title', 'owner_id'])

        # Adding model 'WorkspacePermissions'
        db.create_table(u'goals_workspacepermissions', (
            (u'id', self.gf('django.db.models.fields.AutoField')(primary_key=True)),
            ('group', self.gf('django.db.models.fields.related.ForeignKey')(related_name='usergroups_permissions', to=orm['users.UserGroup'])),
            ('workspace', self.gf('django.db.models.fields.related.ForeignKey')(related_name='usergroups_permissions', to=orm['goals.Workspace'])),
            ('permission', self.gf('django.db.models.fields.IntegerField')(max_length=3)),
            ('uuid', self.gf('uuidfield.fields.UUIDField')(unique=True, max_length=32, blank=True)),
        ))
        db.send_create_signal(u'goals', ['WorkspacePermissions'])

        # Adding unique constraint on 'WorkspacePermissions', fields ['group', 'workspace']
        db.create_unique(u'goals_workspacepermissions', ['group_id', 'workspace_id'])

        # Adding model 'Goal'
        db.create_table(u'goals_goal', (
            (u'id', self.gf('django.db.models.fields.AutoField')(primary_key=True)),
            ('owner', self.gf('django.db.models.fields.related.ForeignKey')(related_name='owned_goals', to=orm['users.MyUser'])),
            ('title', self.gf('django.db.models.fields.CharField')(max_length=200)),
            ('description', self.gf('django.db.models.fields.TextField')(blank=True)),
            ('created_at', self.gf('django.db.models.fields.DateTimeField')(auto_now_add=True, blank=True)),
            ('is_private', self.gf('django.db.models.fields.BooleanField')(default=True)),
            ('uuid', self.gf('uuidfield.fields.UUIDField')(unique=True, max_length=32, blank=True)),
        ))
        db.send_create_signal(u'goals', ['Goal'])

        # Adding unique constraint on 'Goal', fields ['title', 'owner']
        db.create_unique(u'goals_goal', ['title', 'owner_id'])

        # Adding M2M table for field tags on 'Goal'
        m2m_table_name = db.shorten_name(u'goals_goal_tags')
        db.create_table(m2m_table_name, (
            ('id', models.AutoField(verbose_name='ID', primary_key=True, auto_created=True)),
            ('goal', models.ForeignKey(orm[u'goals.goal'], null=False)),
            ('tag', models.ForeignKey(orm[u'goals.tag'], null=False))
        ))
        db.create_unique(m2m_table_name, ['goal_id', 'tag_id'])

        # Adding M2M table for field workspaces on 'Goal'
        m2m_table_name = db.shorten_name(u'goals_goal_workspaces')
        db.create_table(m2m_table_name, (
            ('id', models.AutoField(verbose_name='ID', primary_key=True, auto_created=True)),
            ('goal', models.ForeignKey(orm[u'goals.goal'], null=False)),
            ('workspace', models.ForeignKey(orm[u'goals.workspace'], null=False))
        ))
        db.create_unique(m2m_table_name, ['goal_id', 'workspace_id'])

        # Adding model 'Snippet'
        db.create_table(u'goals_snippet', (
            (u'id', self.gf('django.db.models.fields.AutoField')(primary_key=True)),
            ('goal', self.gf('django.db.models.fields.related.ForeignKey')(related_name='snippets', to=orm['goals.Goal'])),
            ('author', self.gf('django.db.models.fields.related.ForeignKey')(related_name='owned_snippets', to=orm['users.MyUser'])),
            ('title', self.gf('django.db.models.fields.CharField')(max_length=200)),
            ('language', self.gf('django.db.models.fields.CharField')(max_length=100)),
            ('version_number', self.gf('django.db.models.fields.IntegerField')(default=1)),
            ('text', self.gf('django.db.models.fields.TextField')()),
            ('created_at', self.gf('django.db.models.fields.DateTimeField')(auto_now_add=True, blank=True)),
            ('uuid', self.gf('uuidfield.fields.UUIDField')(unique=True, max_length=32, blank=True)),
        ))
        db.send_create_signal(u'goals', ['Snippet'])

        # Adding model 'Version'
        db.create_table(u'goals_version', (
            (u'id', self.gf('django.db.models.fields.AutoField')(primary_key=True)),
            ('author', self.gf('django.db.models.fields.related.ForeignKey')(related_name='owned_versions', to=orm['users.MyUser'])),
            ('language', self.gf('django.db.models.fields.CharField')(max_length=100)),
            ('version_number', self.gf('django.db.models.fields.IntegerField')(default=1)),
            ('text', self.gf('django.db.models.fields.TextField')()),
            ('snippet', self.gf('django.db.models.fields.related.ForeignKey')(related_name='versions', to=orm['goals.Snippet'])),
            ('created_at', self.gf('django.db.models.fields.DateTimeField')(auto_now_add=True, blank=True)),
            ('uuid', self.gf('uuidfield.fields.UUIDField')(unique=True, max_length=32, blank=True)),
        ))
        db.send_create_signal(u'goals', ['Version'])

        # Adding unique constraint on 'Version', fields ['snippet', 'version_number']
        db.create_unique(u'goals_version', ['snippet_id', 'version_number'])


    def backwards(self, orm):
        # Removing unique constraint on 'Version', fields ['snippet', 'version_number']
        db.delete_unique(u'goals_version', ['snippet_id', 'version_number'])

        # Removing unique constraint on 'Goal', fields ['title', 'owner']
        db.delete_unique(u'goals_goal', ['title', 'owner_id'])

        # Removing unique constraint on 'WorkspacePermissions', fields ['group', 'workspace']
        db.delete_unique(u'goals_workspacepermissions', ['group_id', 'workspace_id'])

        # Removing unique constraint on 'Workspace', fields ['title', 'owner']
        db.delete_unique(u'goals_workspace', ['title', 'owner_id'])

        # Removing unique constraint on 'Tag', fields ['title', 'owner']
        db.delete_unique(u'goals_tag', ['title', 'owner_id'])

        # Deleting model 'Tag'
        db.delete_table(u'goals_tag')

        # Deleting model 'Workspace'
        db.delete_table(u'goals_workspace')

        # Deleting model 'WorkspacePermissions'
        db.delete_table(u'goals_workspacepermissions')

        # Deleting model 'Goal'
        db.delete_table(u'goals_goal')

        # Removing M2M table for field tags on 'Goal'
        db.delete_table(db.shorten_name(u'goals_goal_tags'))

        # Removing M2M table for field workspaces on 'Goal'
        db.delete_table(db.shorten_name(u'goals_goal_workspaces'))

        # Deleting model 'Snippet'
        db.delete_table(u'goals_snippet')

        # Deleting model 'Version'
        db.delete_table(u'goals_version')


    models = {
        u'auth.group': {
            'Meta': {'object_name': 'Group'},
            u'id': ('django.db.models.fields.AutoField', [], {'primary_key': 'True'}),
            'name': ('django.db.models.fields.CharField', [], {'unique': 'True', 'max_length': '80'}),
            'permissions': ('django.db.models.fields.related.ManyToManyField', [], {'to': u"orm['auth.Permission']", 'symmetrical': 'False', 'blank': 'True'})
        },
        u'auth.permission': {
            'Meta': {'ordering': "(u'content_type__app_label', u'content_type__model', u'codename')", 'unique_together': "((u'content_type', u'codename'),)", 'object_name': 'Permission'},
            'codename': ('django.db.models.fields.CharField', [], {'max_length': '100'}),
            'content_type': ('django.db.models.fields.related.ForeignKey', [], {'to': u"orm['contenttypes.ContentType']"}),
            u'id': ('django.db.models.fields.AutoField', [], {'primary_key': 'True'}),
            'name': ('django.db.models.fields.CharField', [], {'max_length': '50'})
        },
        u'contenttypes.contenttype': {
            'Meta': {'ordering': "('name',)", 'unique_together': "(('app_label', 'model'),)", 'object_name': 'ContentType', 'db_table': "'django_content_type'"},
            'app_label': ('django.db.models.fields.CharField', [], {'max_length': '100'}),
            u'id': ('django.db.models.fields.AutoField', [], {'primary_key': 'True'}),
            'model': ('django.db.models.fields.CharField', [], {'max_length': '100'}),
            'name': ('django.db.models.fields.CharField', [], {'max_length': '100'})
        },
        u'goals.goal': {
            'Meta': {'unique_together': "(('title', 'owner'),)", 'object_name': 'Goal'},
            'created_at': ('django.db.models.fields.DateTimeField', [], {'auto_now_add': 'True', 'blank': 'True'}),
            'description': ('django.db.models.fields.TextField', [], {'blank': 'True'}),
            u'id': ('django.db.models.fields.AutoField', [], {'primary_key': 'True'}),
            'is_private': ('django.db.models.fields.BooleanField', [], {'default': 'True'}),
            'owner': ('django.db.models.fields.related.ForeignKey', [], {'related_name': "'owned_goals'", 'to': u"orm['users.MyUser']"}),
            'tags': ('django.db.models.fields.related.ManyToManyField', [], {'symmetrical': 'False', 'related_name': "'goals'", 'blank': 'True', 'to': u"orm['goals.Tag']"}),
            'title': ('django.db.models.fields.CharField', [], {'max_length': '200'}),
            'uuid': ('uuidfield.fields.UUIDField', [], {'unique': 'True', 'max_length': '32', 'blank': 'True'}),
            'workspaces': ('django.db.models.fields.related.ManyToManyField', [], {'symmetrical': 'False', 'related_name': "'goals'", 'blank': 'True', 'to': u"orm['goals.Workspace']"})
        },
        u'goals.snippet': {
            'Meta': {'ordering': "('created_at',)", 'object_name': 'Snippet'},
            'author': ('django.db.models.fields.related.ForeignKey', [], {'related_name': "'owned_snippets'", 'to': u"orm['users.MyUser']"}),
            'created_at': ('django.db.models.fields.DateTimeField', [], {'auto_now_add': 'True', 'blank': 'True'}),
            'goal': ('django.db.models.fields.related.ForeignKey', [], {'related_name': "'snippets'", 'to': u"orm['goals.Goal']"}),
            u'id': ('django.db.models.fields.AutoField', [], {'primary_key': 'True'}),
            'language': ('django.db.models.fields.CharField', [], {'max_length': '100'}),
            'text': ('django.db.models.fields.TextField', [], {}),
            'title': ('django.db.models.fields.CharField', [], {'max_length': '200'}),
            'uuid': ('uuidfield.fields.UUIDField', [], {'unique': 'True', 'max_length': '32', 'blank': 'True'}),
            'version_number': ('django.db.models.fields.IntegerField', [], {'default': '1'})
        },
        u'goals.tag': {
            'Meta': {'unique_together': "(('title', 'owner'),)", 'object_name': 'Tag'},
            u'id': ('django.db.models.fields.AutoField', [], {'primary_key': 'True'}),
            'owner': ('django.db.models.fields.related.ForeignKey', [], {'related_name': "'owned_tags'", 'to': u"orm['users.MyUser']"}),
            'title': ('django.db.models.fields.CharField', [], {'max_length': '50'}),
            'uuid': ('uuidfield.fields.UUIDField', [], {'unique': 'True', 'max_length': '32', 'blank': 'True'})
        },
        u'goals.version': {
            'Meta': {'unique_together': "(('snippet', 'version_number'),)", 'object_name': 'Version'},
            'author': ('django.db.models.fields.related.ForeignKey', [], {'related_name': "'owned_versions'", 'to': u"orm['users.MyUser']"}),
            'created_at': ('django.db.models.fields.DateTimeField', [], {'auto_now_add': 'True', 'blank': 'True'}),
            u'id': ('django.db.models.fields.AutoField', [], {'primary_key': 'True'}),
            'language': ('django.db.models.fields.CharField', [], {'max_length': '100'}),
            'snippet': ('django.db.models.fields.related.ForeignKey', [], {'related_name': "'versions'", 'to': u"orm['goals.Snippet']"}),
            'text': ('django.db.models.fields.TextField', [], {}),
            'uuid': ('uuidfield.fields.UUIDField', [], {'unique': 'True', 'max_length': '32', 'blank': 'True'}),
            'version_number': ('django.db.models.fields.IntegerField', [], {'default': '1'})
        },
        u'goals.workspace': {
            'Meta': {'ordering': "('title',)", 'unique_together': "(('title', 'owner'),)", 'object_name': 'Workspace'},
            'created_at': ('django.db.models.fields.DateTimeField', [], {'auto_now_add': 'True', 'blank': 'True'}),
            'description': ('django.db.models.fields.TextField', [], {'blank': 'True'}),
            u'id': ('django.db.models.fields.AutoField', [], {'primary_key': 'True'}),
            'owner': ('django.db.models.fields.related.ForeignKey', [], {'related_name': "'owned_workspaces'", 'to': u"orm['users.MyUser']"}),
            'title': ('django.db.models.fields.CharField', [], {'max_length': '200'}),
            'uuid': ('uuidfield.fields.UUIDField', [], {'unique': 'True', 'max_length': '32', 'blank': 'True'})
        },
        u'goals.workspacepermissions': {
            'Meta': {'unique_together': "(('group', 'workspace'),)", 'object_name': 'WorkspacePermissions'},
            'group': ('django.db.models.fields.related.ForeignKey', [], {'related_name': "'usergroups_permissions'", 'to': u"orm['users.UserGroup']"}),
            u'id': ('django.db.models.fields.AutoField', [], {'primary_key': 'True'}),
            'permission': ('django.db.models.fields.IntegerField', [], {'max_length': '3'}),
            'uuid': ('uuidfield.fields.UUIDField', [], {'unique': 'True', 'max_length': '32', 'blank': 'True'}),
            'workspace': ('django.db.models.fields.related.ForeignKey', [], {'related_name': "'usergroups_permissions'", 'to': u"orm['goals.Workspace']"})
        },
        u'users.myuser': {
            'Meta': {'object_name': 'MyUser'},
            'avatar': ('awesome_avatar.fields.AvatarField', [], {'default': "'avatars/default.jpg'", 'max_length': '100'}),
            'date_joined': ('django.db.models.fields.DateTimeField', [], {'default': 'datetime.datetime.now'}),
            'date_of_birth': ('django.db.models.fields.DateField', [], {'null': 'True'}),
            'email': ('django.db.models.fields.EmailField', [], {'max_length': '75', 'blank': 'True'}),
            'first_name': ('django.db.models.fields.CharField', [], {'max_length': '30', 'blank': 'True'}),
            'groups': ('django.db.models.fields.related.ManyToManyField', [], {'symmetrical': 'False', 'related_name': "u'user_set'", 'blank': 'True', 'to': u"orm['auth.Group']"}),
            u'id': ('django.db.models.fields.AutoField', [], {'primary_key': 'True'}),
            'is_active': ('django.db.models.fields.BooleanField', [], {'default': 'True'}),
            'is_staff': ('django.db.models.fields.BooleanField', [], {'default': 'False'}),
            'is_superuser': ('django.db.models.fields.BooleanField', [], {'default': 'False'}),
            'last_login': ('django.db.models.fields.DateTimeField', [], {'default': 'datetime.datetime.now'}),
            'last_name': ('django.db.models.fields.CharField', [], {'max_length': '30', 'blank': 'True'}),
            'password': ('django.db.models.fields.CharField', [], {'max_length': '128'}),
            'user_permissions': ('django.db.models.fields.related.ManyToManyField', [], {'symmetrical': 'False', 'related_name': "u'user_set'", 'blank': 'True', 'to': u"orm['auth.Permission']"}),
            'username': ('django.db.models.fields.CharField', [], {'unique': 'True', 'max_length': '30'}),
            'uuid': ('uuidfield.fields.UUIDField', [], {'unique': 'True', 'max_length': '32', 'blank': 'True'})
        },
        u'users.usergroup': {
            'Meta': {'object_name': 'UserGroup'},
            'created_at': ('django.db.models.fields.DateTimeField', [], {'auto_now_add': 'True', 'blank': 'True'}),
            'description': ('django.db.models.fields.TextField', [], {}),
            u'id': ('django.db.models.fields.AutoField', [], {'primary_key': 'True'}),
            'owner': ('django.db.models.fields.related.ForeignKey', [], {'related_name': "'owned_groups'", 'to': u"orm['users.MyUser']"}),
            'title': ('django.db.models.fields.CharField', [], {'max_length': '200'}),
            'users': ('django.db.models.fields.related.ManyToManyField', [], {'to': u"orm['users.MyUser']", 'symmetrical': 'False'}),
            'uuid': ('uuidfield.fields.UUIDField', [], {'unique': 'True', 'max_length': '32', 'blank': 'True'})
        }
    }

    complete_apps = ['goals']